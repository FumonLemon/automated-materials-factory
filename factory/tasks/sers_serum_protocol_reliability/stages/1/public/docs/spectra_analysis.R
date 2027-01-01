######################################################################################
#                                                                                    #
#Code to load, preprocess, analyze the dataset associated with the paper entitled    #
#"Direct comparison of different protocols to obtain Surface enhanced Raman spectra  #
#of human serum"                                                                     #
#                                                                                    #                                                                                  #
#Code by Alois Bonifacio using R version 4.1.2 (2024-04-24)                          #
# platform x86_64-w64-mingw32/x64,run on a Intel(R) Core(TM) i7-6500U CPU            #
# \@ 2.50GHz, 2592 Mhz, 2 cores with a Microsoft Windows 10 Home and RStudio         #
#Version 1.3.1093 the code allows to analyze the data and produce the figures and    #
#tables as shown in the paper,                                                       #
#                                                                                    #
#ATTENTION!!! The code requires the following libraries for R installed:             #
#hyperSpec (0.100.0), baseline (1.3-1), MALDIquant (1.22.1), plyr (1.8.7)            #
#                                                                                    #
#                                                                                    #
# Authors: Alois Bonifacio; Roberto Gobbato; Stefano Fornasaro; Valter Sergo.        #
#Affiliation: University of Trieste                                                  #
#                                                                                    #   
######################################################################################


# PART 1: load spectral dataset to import data from XX ASCII files containing 
#spectra in hyperSpec object spc and attach metadata (...)

# import data in R using hyperSpec package and custom import function "scan.txt.BWTek"

rm(list=ls());gc() # clean up environment

library(hyperSpec) # call hyperSpec library


# define function to import files with spectra from BWTek instrument

scan.txt.BWtek <- function (files = "*.txt",  ..., label = list ()) {
  
  label <-  modifyList (list (.wavelength = expression(paste("Raman shift (", cm^-1, ")", sep = "")),
                              
                              spc = "Intensity (a.u.)"),label)
  
  ## find the files
  
  files <- Sys.glob (files)
  
  if (length (files) == 0){
    
    warning ("No files found.")
    
    return (new ("hyperSpec"))
    
  }
  
  ## read the first file
  
  mydf <- read.table(files[1], sep=";", dec=",", skip=90)
  mydf<- mydf[,c(4,8)]
  
  ## first column gives the wavelength vector
  
  wavelength <- mydf [, 1]
  
  ## preallocate the spectra matrix:
  
  ##  one row per file x as many columns as the first file has
  
  spc <- matrix (ncol = nrow (mydf), nrow = length (files))
  
  ## the first file's data goes into the first row
  
  spc [1, ] <- mydf [, 2]
  
  ## now read the remaining files
  
  for (f in seq_along(files[-1])) {
    
    mydf <- read.table(files[f], sep=";", dec=",", skip=90)
    
    mydf<- mydf[,c(4,8)]
    
    spc [f, ] <- mydf[, 2]
    
  }
  
  ## make the hyperSpec object
  
  new ("hyperSpec", wavelength = wavelength, spc = spc,
       
       label = label)
  
}


# Specify path with original .txt data files of the spectral dataset of spectra setwd("C:/path")

#!!! ATTENTION !!! INSERT THE CORRECT PATH TO .txt FILES WITH SPECTRA


setwd("C:/yourpath")

# import the files into R using the scan.txt.BWtek function

# get filenames

spectra_files <- list.files(pattern = "\\.txt", recursive = T)

# import data (it might take a while)

spc <- lapply (spectra_files, scan.txt.BWtek)

spc <- collapse (spc)

spc$file <- spectra_files

rm(spectra_files); rm(scan.txt.BWtek)


# extract metadata from file names and assign metadata to hyperSpec object spc

# get metadata from filename

meta <- strsplit(tools::file_path_sans_ext(spc$file), "_")

sapply(meta, "[", 2)

# assign metadata

spc$rep <- as.numeric(sapply(meta, "[", 2)) # replica

spc$protocol <- as.numeric(substr(sapply(meta, "[", 3),2,2)) # protocol used (1,2,3,4,5)
rm(meta)



spc_unprocessed <- spc # save unprocessed spectra


# PART 2: spectral data preprocessing to fit and subtract a baseline and normalize spectra

# load data

spc <- spc[,,300~1900] # crop spectral region of interest

spc <- apply (spc, 1, function (x){x-min(x)}) # apply offset to zero

spc_cropped <- spc

# calculate and subtract baseline

library(baseline) # call baseline library

bl <- baseline (spc [[]],  method='als',lambda = 4, p = 0.005, maxit = 100) #method 2

spc [[]] <- getCorrected (bl)

rm(bl)

spc <- spc[,,400 ~ 1800] # restrict spectral region after baseline subtraction (eliminates "tails")

spc_baseline <- spc

# normalization (vector)

factor <- apply (spc, 1,function(x){sqrt(sum(x^2))})

spc <- sweep (spc, 1, factor, "/")

rm(factor)

spc_norm <- spc


# PART 3: PLOTTING FIGURES

##PLOTTING FIGURE 2A

spc <- spc_cropped

X11(width=5,height=6.6) # open new X11 graphic device of specific size


library(plyr) # call library dplyr

layout(matrix(c(5,4,3,2,1), 5, 1, byrow = TRUE), heights=c(1.5,1,1,1,1.6)) # create figure layout

par(mar=c(5.1, 5.1, 0, 5.1)) # set plot margins

# calculate y limits

ylim_up <- max(spc[spc$protocol==1][,,400:1800], na.rm=T) + max(spc[spc$protocol==1][,,400:1800], na.rm=T)/10

ylim_lo <- -max(spc[spc$protocol==1][,,400:1800], na.rm=T)/10

# plot data for first protocol (bottom)

plot(spc[spc$protocol==1][,,400:1800], col=rgb(0,0,0,0.4), zeroline=list(col=rgb(0,0,0,0)),
     
     axis.args = list(yaxt="n", xaxt="n"),
     
     title.args = list(ylab=NA, xlab=NA), plot.args = list(yaxs="i", ylim=c(ylim_lo,ylim_up)))

mtext("Raman shift (cm-1)", side=1, line=3, cex=1) # label x axis

axis(1, cex.axis=1.5) # add x axis

axis(4, at=ylim_up/2, labels=1, las=2, mgp = c(3, 0.75, 0), tck=-0.05, cex.axis=1.5) # add # protocol label

# set upped and lower end for counts bar

if (ylim_up < 1){
  
  up_end <- round(max(spc[spc$protocol==1][,,400:1800], na.rm=T))
  
} else {up_end <- floor(max(spc[spc$protocol==1][,,400:1800], na.rm=T))}

lo_end <- up_end - ylim_up/3

if(up_end-lo_end > 0.03){cts_int <- round_any(up_end-lo_end,0.01)}

if(up_end-lo_end > 0.3){cts_int <- round_any(up_end-lo_end,0.1)}

if(up_end-lo_end > 30){cts_int <- round_any(up_end-lo_end,10)}

if(up_end-lo_end > 300){cts_int <- round_any(up_end-lo_end,100)}

if(up_end-lo_end > 3000){cts_int <- round_any(up_end-lo_end,1000)}

arrows(1810, up_end ,1810 , up_end-cts_int, angle=90, length=0.03, code = 3) # draw counts bar

text(1795, up_end-cts_int/2, labels=cts_int, adj=1, cex=0.9) # add counts beside bar

box() # create box around first plot

par(mar=c(0, 5.1, 0, 5.1)) # set different margins for next plots

# for loop to plot data for protocols 2 to 4 (same as above)

for(i in c(2:5)){
  
  if (i==5){par(mar=c(0, 5.1, 4.1, 5.1))}
  
  ylim_up <- max(spc[spc$protocol==i][,,400:1800], na.rm=T) + max(spc[spc$protocol==i][,,400:1800], na.rm=T)/10
  
  ylim_lo <- -max(spc[spc$protocol==i][,,400:1800], na.rm=T)/10
  
  plot(spc[spc$protocol==i][,,400:1800], col=rgb(0,0,0,0.4), axis.args = list(xaxt="n", yaxt="n"), zeroline=list(col=rgb(0,0,0,0)),
       
       title.args = list(ylab=NA), plot.args = list(yaxs="i", ylim=c(ylim_lo,ylim_up)))
  
  axis(4, at=ylim_up/2, labels=i, las=2, mgp = c(3, 0.75, 0), tck=-0.05, cex.axis=1.5)
  
  if (ylim_up < 1){
    
    up_end <- round(max(spc[spc$protocol==i][,,400:1800], na.rm=T))
    
  } else {up_end <- floor(max(spc[spc$protocol==i][,,400:1800], na.rm=T))}
  
  lo_end <- up_end - ylim_up/3
  
  if(up_end-lo_end > 0.1){cts_int <- round_any(up_end-lo_end,0.01)}
  
  if(up_end-lo_end > 1){cts_int <- round_any(up_end-lo_end,0.1)}
  
  if(up_end-lo_end > 100){cts_int <- round_any(up_end-lo_end,10)}
  
  if(up_end-lo_end > 1000){cts_int <- round_any(up_end-lo_end,100)}
  
  if(up_end-lo_end > 10000){cts_int <- round_any(up_end-lo_end,1000)}
  
  arrows(1810, up_end ,1810 , up_end-cts_int, angle=90, length=0.03, code = 3)
  
  text(1795, up_end-cts_int/2, labels=cts_int, adj=1, cex=0.9)
  
  if (i==3){
    
    mtext("Intensity (counts)",side =2,line=1, cex=1)
    
    mtext("# Protocol", side=4, line=2.5, cex=1)}
  
  box()
  
}


#Figure 2B

spc <- spc_baseline

dev.off()

X11(width=5,height=6.6) # open new X11 graphic device of specific size


library(plyr)

layout(matrix(c(5,4,3,2,1), 5, 1, byrow = TRUE), heights=c(1.5,1,1,1,1.6))

par(mar=c(5.1, 5.1, 0, 5.1))

ylim_up <- max(spc[spc$protocol==1][,,400:1800], na.rm=T) + max(spc[spc$protocol==1][,,400:1800], na.rm=T)/3

ylim_lo <- -max(spc[spc$protocol==1][,,400:1800], na.rm=T)/10

plot(spc[spc$protocol==1][,,400:1800], col=rgb(0,0,0,0.4), zeroline=list(col=rgb(0,0,0,0)),
     
     axis.args = list(yaxt="n", xaxt="n"),
     
     title.args = list(ylab=NA, xlab=NA), plot.args = list(yaxs="i", ylim=c(ylim_lo,ylim_up)))

mtext("Raman shift (cm-1)", side=1, line=3, cex=1)

axis(1, cex.axis=1.5)

axis(4, at=ylim_up/2, labels=1, las=2, mgp = c(3, 0.75, 0), tck=-0.05, cex.axis=1.5)

if (ylim_up < 1){
  
  up_end <- round(max(spc[spc$protocol==1][,,400:1800], na.rm=T) + max(spc[spc$protocol==1][,,400:1800], na.rm=T)/10, 2)
  
} else {up_end <- floor(max(spc[spc$protocol==1][,,400:1800], na.rm=T) + max(spc[spc$protocol==1][,,400:1800], na.rm=T)/10)}

lo_end <- up_end - ylim_up/3

if(up_end-lo_end > 0.03){cts_int <- round_any(up_end-lo_end,0.01)}

if(up_end-lo_end > 0.3){cts_int <- round_any(up_end-lo_end,0.1)}

if(up_end-lo_end > 30){cts_int <- round_any(up_end-lo_end,10)}

if(up_end-lo_end > 300){cts_int <- round_any(up_end-lo_end,100)}

if(up_end-lo_end > 3000){cts_int <- round_any(up_end-lo_end,1000)}

arrows(1810, up_end ,1810 , up_end-cts_int, angle=90, length=0.03, code = 3)

text(1795, up_end-cts_int/2, labels=cts_int, adj=1, cex=0.9)

box()

# detect peaks and apply labels

library(MALDIquant)

spc_med <- aggregate(spc, 2, by=list(spc$protocol), FUN = median)

spec <- createMassSpectrum(as.vector(spc_med@wavelength),as.vector(spc_med[1]$spc))

peaks <- detectPeaks(spec,halfWindowSize=12, method=c("MAD", "SuperSmoother"), SNR=2.2)

peaks@intensity <- apply(spc[spc$protocol==1][,,peaks@mass]$spc,2,max)

labelPeaks(peaks, digits=0, underline=FALSE,  srt=90,avoidOverlap=FALSE , adj=c(-0.2,0.4), cex=0.9)

rm(peaks); rm(spc_med); rm(spec); rm(i)


par(mar=c(0, 5.1, 0, 5.1))

for(i in c(2:5)){
  
  if (i==5){par(mar=c(0, 5.1, 4.1, 5.1))}
  
  ylim_up <- max(spc[spc$protocol==i][,,400:1800], na.rm=T) + max(spc[spc$protocol==i][,,400:1800], na.rm=T)/3
  
  ylim_lo <- -max(spc[spc$protocol==i][,,400:1800], na.rm=T)/10
  
  plot(spc[spc$protocol==i][,,400:1800], col=rgb(0,0,0,0.4), axis.args = list(xaxt="n", yaxt="n"), zeroline=list(col=rgb(0,0,0,0)),
       
       title.args = list(ylab=NA), plot.args = list(yaxs="i", ylim=c(ylim_lo,ylim_up)))
  
  axis(4, at=ylim_up/2, labels=i, las=2, mgp = c(3, 0.75, 0), tck=-0.05, cex.axis=1.5)
  
  if (ylim_up < 1){
    
    up_end <- round(max(spc[spc$protocol==i][,,400:1800], na.rm=T) + max(spc[spc$protocol==i][,,400:1800], na.rm=T)/10, 2)
    
  } else {up_end <- floor(max(spc[spc$protocol==i][,,400:1800], na.rm=T) + max(spc[spc$protocol==i][,,400:1800], na.rm=T)/10)}
  
  lo_end <- up_end - ylim_up/3
  
  if(up_end-lo_end > 0.1){cts_int <- round_any(up_end-lo_end,0.01)}
  
  if(up_end-lo_end > 1){cts_int <- round_any(up_end-lo_end,0.1)}
  
  if(up_end-lo_end > 100){cts_int <- round_any(up_end-lo_end,10)}
  
  if(up_end-lo_end > 1000){cts_int <- round_any(up_end-lo_end,100)}
  
  if(up_end-lo_end > 10000){cts_int <- round_any(up_end-lo_end,1000)}
  
  #cts_int <- round_any(up_end-lo_end,1000)
  
  arrows(1810, up_end ,1810 , up_end-cts_int, angle=90, length=0.03, code = 3)
  
  text(1795, up_end-cts_int/2, labels=cts_int, adj=1, cex=0.9)
  
  if (i==3){
    
    mtext("Intensity (counts)",side =2,line=1, cex=1)
    
    mtext("# Protocol", side=4, line=2.5, cex=1)}
  
  box()
  
  # detect peaks and apply labels
  
  spc_med <- aggregate(spc, 2, by=list(spc$protocol), FUN = median)
  
  spec <- createMassSpectrum(as.vector(spc_med@wavelength),as.vector(spc_med[i]$spc))
  
  peaks <- detectPeaks(spec,halfWindowSize=12, method=c("MAD", "SuperSmoother"), SNR=2.2)
  
  peaks@intensity <- apply(spc[spc$protocol==i][,,peaks@mass]$spc,2,max)
  
  labelPeaks(peaks, digits=0, underline=FALSE,  srt=90,avoidOverlap=FALSE , adj=c(-0.2,0.4), cex=0.9)
  
  rm(peaks); rm(spc_med); rm(spec); rm(i)
  
}

#Figure 2C

spc <- spc_norm

dev.off()

X11(width=5,height=6.6) # open new X11 graphic device of specific size


library(plyr)

layout(matrix(c(5,4,3,2,1), 5, 1, byrow = TRUE), heights=c(1.5,1,1,1,1.6))

par(mar=c(5.1, 5.1, 0, 5.1))

ylim_up <- max(spc[spc$protocol==1][,,400:1800], na.rm=T) + max(spc[spc$protocol==1][,,400:1800], na.rm=T)/3

ylim_lo <- -max(spc[spc$protocol==1][,,400:1800], na.rm=T)/10

plot(spc[spc$protocol==1][,,400:1800], col=rgb(0,0,0,0.4), zeroline=list(col=rgb(0,0,0,0)),
     
     axis.args = list(yaxt="n", xaxt="n"),
     
     title.args = list(ylab=NA, xlab=NA), plot.args = list(yaxs="i", ylim=c(ylim_lo,ylim_up)))

mtext("Raman shift (cm-1)", side=1, line=3, cex=1)

axis(1, cex.axis=1.5)

axis(4, at=ylim_up/2, labels=1, las=2, mgp = c(3, 0.75, 0), tck=-0.05, cex.axis=1.5)

if (ylim_up < 1){
  
  up_end <- round(max(spc[spc$protocol==1][,,400:1800], na.rm=T) + max(spc[spc$protocol==1][,,400:1800], na.rm=T)/10, 2)
  
} else {up_end <- floor(max(spc[spc$protocol==1][,,400:1800], na.rm=T) + max(spc[spc$protocol==1][,,400:1800], na.rm=T)/10)}

lo_end <- up_end - ylim_up/3

if(up_end-lo_end > 0.03){cts_int <- round_any(up_end-lo_end,0.01)}

if(up_end-lo_end > 0.3){cts_int <- round_any(up_end-lo_end,0.1)}

if(up_end-lo_end > 30){cts_int <- round_any(up_end-lo_end,10)}

if(up_end-lo_end > 300){cts_int <- round_any(up_end-lo_end,100)}

if(up_end-lo_end > 3000){cts_int <- round_any(up_end-lo_end,1000)}

arrows(1810, up_end ,1810 , up_end-cts_int, angle=90, length=0.03, code = 3)

text(1795, up_end-cts_int/2, labels=cts_int, adj=1, cex=0.9)

box()



# detect peaks and apply labels

spc_med <- aggregate(spc, 2, by=list(spc$protocol), FUN = median)

spec <- createMassSpectrum(as.vector(spc_med@wavelength),as.vector(spc_med[1]$spc))

peaks <- detectPeaks(spec,halfWindowSize=12, method=c("MAD", "SuperSmoother"), SNR=2.2)

peaks@intensity <- apply(spc[spc$protocol==1][,,peaks@mass]$spc,2,max)

labelPeaks(peaks, digits=0, underline=FALSE,  srt=90,avoidOverlap=FALSE , adj=c(-0.2,0.4), cex=0.9)

rm(peaks); rm(spc_med); rm(spec); rm(i)



par(mar=c(0, 5.1, 0, 5.1))

for(i in c(2:5)){
  
  if (i==5){par(mar=c(0, 5.1, 4.1, 5.1))}
  
  ylim_up <- max(spc[spc$protocol==i][,,400:1800], na.rm=T) + max(spc[spc$protocol==i][,,400:1800], na.rm=T)/3
  
  ylim_lo <- -max(spc[spc$protocol==i][,,400:1800], na.rm=T)/10
  
  plot(spc[spc$protocol==i][,,400:1800], col=rgb(0,0,0,0.4), axis.args = list(xaxt="n", yaxt="n"), zeroline=list(col=rgb(0,0,0,0)),
       
       title.args = list(ylab=NA), plot.args = list(yaxs="i", ylim=c(ylim_lo,ylim_up)))
  
  axis(4, at=ylim_up/2, labels=i, las=2, mgp = c(3, 0.75, 0), tck=-0.05, cex.axis=1.5)
  
  if (ylim_up < 1){
    
    up_end <- round(max(spc[spc$protocol==i][,,400:1800], na.rm=T) + max(spc[spc$protocol==i][,,400:1800], na.rm=T)/10, 2)
    
  } else {up_end <- floor(max(spc[spc$protocol==i][,,400:1800], na.rm=T) + max(spc[spc$protocol==i][,,400:1800], na.rm=T)/10)}
  
  lo_end <- up_end - ylim_up/3
  
  if(up_end-lo_end > 0.1){cts_int <- round_any(up_end-lo_end,0.01)}
  
  if(up_end-lo_end > 1){cts_int <- round_any(up_end-lo_end,0.1)}
  
  if(up_end-lo_end > 100){cts_int <- round_any(up_end-lo_end,10)}
  
  if(up_end-lo_end > 1000){cts_int <- round_any(up_end-lo_end,100)}
  
  if(up_end-lo_end > 10000){cts_int <- round_any(up_end-lo_end,1000)}
  
  #cts_int <- round_any(up_end-lo_end,1000)
  
  arrows(1810, up_end ,1810 , up_end-cts_int, angle=90, length=0.03, code = 3)
  
  text(1795, up_end-cts_int/2, labels=cts_int, adj=1, cex=0.9)
  
  if (i==3){
    
    mtext("Normalized intensity (a.u.)",side =2,line=1, cex=1)
    
    mtext("# Protocol", side=4, line=2.5, cex=1)}
  
  box()
  
  # detect peaks and apply labels
  
  spc_med <- aggregate(spc, 2, by=list(spc$protocol), FUN = median)
  
  spec <- createMassSpectrum(as.vector(spc_med@wavelength),as.vector(spc_med[i]$spc))
  
  peaks <- detectPeaks(spec,halfWindowSize=12, method=c("MAD", "SuperSmoother"), SNR=2.2)
  
  peaks@intensity <- apply(spc[spc$protocol==i][,,peaks@mass]$spc,2,max)
  
  labelPeaks(peaks, digits=0, underline=FALSE,  srt=90,avoidOverlap=FALSE , adj=c(-0.2,0.4), cex=0.9)
  
  rm(peaks); rm(spc_med); rm(spec); rm(i)
  
}


#PLOTTING FIGURE 3

library(hyperSpec) # call hyperSpec library

spc <- spc_norm

# create empty dataframe for distances, with a column for each protocol, row for each spectrum

distdf <- data.frame(matrix(data=NA, nrow=15, ncol=5))

colnames(distdf) <- c(1:5)

for(i in c(1:5)){
  
  #0. restict data to one protocol
  
  data <- spc[spc$protocol==i]$spc
  
  #1. calculate median for a protocol
  
  med <- apply(data, 2, median)
  
  #2. add median to spc matrix
  
  data <- rbind(med, data)
  
  #3. caculate distance
  
  ed <- as.matrix(dist(data, method="euclidean"))
  
  #4. assign values to distdf dataframe
  
  distdf[,i]<- ed[1,2:16]
  
}


dev.off()

X11(4.6,5)

# plot stripchart with distances

boxplot(distdf, col="white",outline=F, boxwex=0.5, border=rgb(0,0,0,1),
        
        xlab="# Protocol", ylab="euclidean dist. from median (a.u)")


stripchart(distdf, method="jitter", v=T, pch=c(0:4), col=rgb(0,0,0,0.6),
           
           cex=1, xlim=c(0.7,5.3), jitter=0.1, add=T)


##PLOTTING FIGURE 4

#Figure 4A

# create PCA scoreplot

pca <- prcomp(data.frame(spc$spc), scale=F, center=T)

dev.off()

X11(4.6,5)

# create dataframe with group and scores

PCx <- 1
PCy <- 2

PCAdf <- data.frame(spc$protocol, pca$x[,PCx], pca$x[,PCy])

colnames(PCAdf) <- c("group", paste("PC",PCx, sep=""), paste("PC",PCy, sep=""))

pchs <- c(0:9)[1:length(unique(as.factor(PCAdf[,1])))]

plot(PCAdf[,2], PCAdf[,3],
     
     #col=as.factor(PCAdf[,1]),
     
     #col = as.factor(spc$rep),
     
     cex=1.2,
     
     pch=pchs[as.factor(PCAdf[,1])],
     
     xlab=paste("PC",PCx," (",round(summary(pca)$importance[2,PCx]*100,0),"%)", sep=""),
     
     ylab=paste("PC",PCy," (",round(summary(pca)$importance[2,PCy]*100,0),"%)", sep=""))

abline(v=0, lty=2, col="grey")

abline(h=0, lty=2, col="grey")


legend("bottomright", legend=paste(rep("protocol",5),sort(unique(as.factor(PCAdf[,1])))),
       
       pch=pchs, box.lty=0,
       
       #col=c(1:5),
       
       cex=0.9, pt.cex=1.2)

box()


#Figure 4B

# plot loadings for n PCs

dev.off()

X11(4.6,5)


nPC <- c(1:2) # specify number of PC to be plotted

stackoff <- 0.4 # stacking between two loadings

margins <- 0.08 # top and bottom margins

zerolines <- c(0:(length(nPC)-1))*stackoff

plot(spc@wavelength, pca$rotation[,nPC[1]], type="l", ylim=c(min(pca$rotation[,nPC[1]])- margins,
                                                             
                                                             zerolines[length(nPC)] + max(pca$rotation[,length(nPC)] + margins)),
     
     xlab = expression(paste("Raman shift (", cm^-1, ")", sep = "")),
     
     ylab = "", yaxt="n")

for (i in c(2:length(nPC))){
  
  print(i)
  
  lines(spc@wavelength, pca$rotation[,nPC[i]]+ zerolines[i])
  
}

abline(h=zerolines, lty=2)

axis(side = 2, at = zerolines,
     
     labels = paste(rep("PC",length(nPC)), nPC, sep=""),
     
     las=2, cex.axis=0.8, tick=F, line=-0.7)

mtext(side=2, "PC loadings (a.u.)", line=2.5)


# label peaks

require(MALDIquant)

for (i in (1:length(nPC))){
  
  mspec1 <- createMassSpectrum(as.vector(spc@wavelength),as.vector(pca$rotation[,nPC[i]]))
  
  peaks1 <- detectPeaks(mspec1,halfWindowSize=21, method=c("MAD", "SuperSmoother"), SNR=1.7)
  
  peaks1@intensity <- peaks1@intensity + zerolines[i]
  
  labelPeaks(peaks1, digits=0, underline=FALSE, srt=90,avoidOverlap=FALSE , adj=c(-0.2,0.4))
  
  mspec1 <- createMassSpectrum(as.vector(spc@wavelength),as.vector(-pca$rotation[,nPC[i]]))
  
  peaks1 <- detectPeaks(mspec1,halfWindowSize=21, method=c("MAD", "SuperSmoother"), SNR=1.7)
  
  labelPeaks(peaks1, absoluteVerticalPos = -peaks1@intensity + zerolines [i],
             
             digits=0, underline=FALSE, srt=90,avoidOverlap=FALSE , adj=c(1.2,0.4))
  
}




