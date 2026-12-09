# Data preparation
# Read a CSV and keep discretionary stop records with valid dates and times.
# Input: csv_path, a character string giving the path to the CSV.
# Output: A data frame with day (weekday factor), hour (integer 0–23),and ResultOfStop (character).
library(dplyr)
library(tidyr)
read_discretionary_stops <- function(csv_path) {
  stops <- read.csv(csv_path, colClasses = "character")
  stops <- stops[which(stops$CallForService == "N"),c("StopDate", "StopTime", "ResultOfStop")]
  date <- as.Date(stops$StopDate, format = "%m/%d/%Y")
  time <- strptime(stops$StopTime, format = "%H:%M", tz = "UTC")
  stops$day <- factor(as.POSIXlt(date)$wday,levels = c(1:6, 0),labels = c("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"))
  stops$hour <- time$hour
  valid_time <- !is.na(stops$day) & !is.na(stops$hour)
  stops[valid_time, c("day", "hour", "ResultOfStop")]
}

# Count discretionary stop records by weekday and hour.
# Input: A data frame with day (weekday factor) and hour (integer 0–23).
# Output: A table with day, hour, and n_stops, including zero-count slots.
count_stops_by_time <- function(stops_clean) {
  stops_clean |>
    count(day, hour, name = "n_stops") |>
    complete(day, hour = 0:23, fill = list(n_stops = 0L))
}

# Summarize stop volume, arrest rates, and citation rates.
# Input: A data frame with day (weekday factor), hour (integer 0–23),and ResultOfStop (character).
# Output: One row per observed weekday-hour slot with n_stops,n_with_outcome, arrest_rate, and citation_rate. Each rate uses records with a reported outcome as its denominator. A slot with no reported outcomes has NA rates.
summarize_stop_outcomes <- function(stops_clean) {
  stops_clean |>
    mutate(
      outcome = trimws(ResultOfStop),
      has_outcome = !is.na(outcome) & outcome != "",
      arrested = grepl("Custodial arrest", outcome, ignore.case = TRUE),
      cited = grepl(
        "Citation for infraction|In[-–]field cite and release",
        outcome,
        ignore.case = TRUE
      )
    ) |>
    group_by(day, hour) |>
    summarise(
      n_stops = n(),
      n_with_outcome = sum(has_outcome),
      arrest_rate = sum(arrested & has_outcome) / na_if(n_with_outcome, 0L),
      citation_rate = sum(cited & has_outcome) / na_if(n_with_outcome, 0L),
      .groups = "drop"
    )
}