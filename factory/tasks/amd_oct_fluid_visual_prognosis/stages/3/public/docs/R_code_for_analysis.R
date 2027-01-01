################################################
# install packages
install.packages("tidyverse")
install.packages("see")

# load packages
library(tidyverse)
library(see)

# load anonymised dataset
df <-  as.data.frame(read.csv("dataframe.csv", header = TRUE, stringsAsFactors = FALSE))


################################################
# Function to summarise data into means & error margin
################################################
summarySE <- function(data=NULL, measurevar, groupvars=NULL, na.rm=FALSE,
                      conf.interval=.95, .drop=TRUE) {
  library(plyr)
  length2 <- function (x, na.rm=FALSE) {
    if (na.rm) sum(!is.na(x))
    else       length(x)
  }
  datac <- ddply(data, groupvars, .drop=.drop,
                 .fun = function(xx, col) {
                   c(N    = length2(xx[[col]], na.rm=na.rm),
                     mean = mean   (xx[[col]], na.rm=na.rm),
                     sd   = sd     (xx[[col]], na.rm=na.rm)
                   )
                 },
                 measurevar
  )
  datac <- rename(datac, c("mean" = measurevar))
  datac$se <- datac$sd / sqrt(datac$N)
  ciMult <- qt(conf.interval/2 + .5, datac$N-1)
  datac$ci <- datac$se * ciMult
  return(datac)
}
################################################

# Absolute VA values & retinal volumes
mean_va_gather <- summarySE(df, measurevar= "va", groupvars = c("inj_num"), na.rm = T) 

vol_gather <- gather(df, "layer","volume", 
                     c(vol_irf, vol_rpe, vol_srf, vol_ped, vol_shrm, vol_intrarethyperreflect) ) %>%
  mutate(volume = as.numeric(volume)) %>%
  filter(
    layer == "vol_irf"
    | layer == "vol_rpe"
    | layer == "vol_srf"
    | layer == "vol_shrm"
    | layer == "vol_ped"
    | layer == "vol_intrarethyperreflect")

mean_vol_gather <- summarySE(vol_gather, measurevar= "volume", groupvars = c("layer","inj_num"), na.rm = T) %>%
  left_join(mean_va_gather, by = "inj_num")

# Change in VA & retinal volumes frombaseline

mean_vachange_gather <- summarySE(df, measurevar= "va_change", groupvars = c("inj_num"), na.rm = T) 

vol_change_gather <- gather(df, "layer","volume",
                            c(vol_irf_change, vol_rpe_change, vol_srf_change, vol_ped_change, vol_shrm_change,vol_intrarethyperreflect_change) ) %>%
  mutate(volume = as.numeric(volume)) %>%
  filter(
    layer == "vol_irf_change"
    | layer == "vol_rpe_change"
    | layer == "vol_srf_change"
    | layer == "vol_shrm_change"
    | layer == "vol_ped_change"
    | layer == "vol_intrarethyperreflect_change")

mean_vol_change_gather <- summarySE(vol_change_gather, measurevar= "volume", groupvars = c("layer","inj_num"), na.rm = T) %>%
  left_join(mean_vachange_gather, by = "inj_num")



################################################
# Line graphs
################################################
# Absolute values
ggplot((mean_vol_gather ), 
       aes(x=as.numeric(inj_num), y = volume, 
           color = layer, group = layer)) + 
  geom_line(size= 1) +
  geom_point(size= 1) + 
  geom_errorbar(aes(ymin = volume-ci.x, ymax = volume+ci.x), width=.1) +
  geom_line(aes(y = va/10^1.7, color = "VA")) +
  geom_point(aes(y = va/10^1.7, color = "VA") , size = 1) + 
  geom_errorbar(aes(ymin = (va-ci.y)/10^1.7, ymax = (va+ci.y)/10^1.7, color = "VA"), width=.1) +
  scale_x_continuous(breaks = c(1,2,3,4,5),
                     labels = c("Baseline", "Post-injection 1","Post-injection 2","Post-injection 3", "Month 12")) +
  scale_y_continuous(sec.axis = sec_axis(~.*10^1.7, name = "VA (ETDRS letters)")) +
  labs(
    x = "Injection",
    y = expression(paste(Volume (mm^3))),
    colour = "") +
  ggtitle("a) Absolute values") +
  scale_colour_manual(values = c("#333333","#1380A1","#990000","#FAAB18","#588300", "#310084", "darkgrey"),
                      labels = c("VA", "HRF", "IRF", "PED", "RPE", "SHRM", "SRF")) +
  theme_bw() + 
  theme(plot.title = element_text(size = 14),
        axis.title = element_text(size = 12),
        axis.text = element_text(size = 12)) +
  theme(legend.position = "right")

# Basline change 
ggplot(((mean_vol_change_gather %>% filter(!inj_num == "5"))), 
         aes(x=as.numeric(inj_num), y = volume, 
             color = layer, group = layer)) + 
  geom_line(size= 1) +
  geom_point(size= 1) + 
  geom_errorbar(aes(ymin = volume-ci.x, ymax = volume+ci.x), width=.1) +
  geom_line(aes(y = va_change/10^1.7, color = "VA")) +
  geom_point(aes(y = va_change/10^1.7, color = "VA") , size = 1) + 
  geom_errorbar(aes(ymin = (va_change-ci.y)/10^1.7, ymax = (va_change+ci.y)/10^1.7, color = "VA"), width=.1) +
  scale_x_continuous(breaks = c(1,2,3,4,5),
                     labels = c("Baseline", "Post-injection 1","Post-injection 2","Post-injection 3", "Post-injection 12")) +
  scale_y_continuous(sec.axis = sec_axis(~.*10^1.7, name = "VA (ETDRS letters)")) +
  labs(
    x = "Injection",
    y = expression(paste(Volume (mm^3))),
    colour = "") +
  ggtitle("b) Post-injection change") +
  scale_colour_manual(values = c("#333333","#1380A1","#990000","#FAAB18","#588300", "#310084", "darkgrey"),
                      labels = c("VA", "HRF", "IRF", "PED", "RPE", "SHRM", "SRF")) +
  theme_bw() + 
  theme(plot.title = element_text(size = 14),
        axis.title = element_text(size = 12),
        axis.text = element_text(size = 12)) +
  theme(legend.position = "right")


################################################
# Distribution plots
################################################
# Visual acuity
  ggplot(df, aes(x= inj_num, y= va, group = inj_num)) +
  stat_boxplot(geom = "errorbar", width = 0.1, position = position_nudge(x = -0.1)) + 
  geom_boxplot(width=0.1, fill = "darkgrey", position = position_nudge(x = -0.1), outlier.size = 0.2) +
  geom_violinhalf(width = 0.4, fill = NA, linetype = "dotted") +
  geom_dotplot(binaxis = "y", binwidth = 0.6, dotsize = 0.2) + 
  theme_bw() +
  scale_x_continuous(breaks = c(1,2,3,4),
                     labels = c("Baseline", "Post-injection 1","Post-injection 2","Post-injection 3")) +
  labs(
    x = "",
    y = "Visual acuity (ETDRS letters)",
    colour = "") +
  ggtitle("Visual acuity") +
  theme(legend.position = "right") +
  theme(plot.title = element_text(size = 14),
        axis.title = element_text(size = 12),
        axis.text = element_text(size = 12)) 





