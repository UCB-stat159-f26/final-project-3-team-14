source("scripts/stop_analysis.R")
test_csv <- tempfile(fileext = ".csv")
write.csv(
  data.frame(
    StopDate = rep("01/01/2024", 4),
    StopTime = c("09:15", "09:30", "09:45", "09:55"),
    CallForService = c("N", "N", "N", "Y"),
    ResultOfStop = c(
      "Custodial arrest without warrant|Citation for infraction",
      "Verbal warning",
      NA_character_,
      "Citation for infraction"
    )
  ),
  test_csv,
  row.names = FALSE
)

# Test reading, filtering, and time conversion.
stops_clean <- read_discretionary_stops(test_csv)
file.remove(test_csv)

if (nrow(stops_clean) != 3 ||
    any(stops_clean$day != "Mon") ||
    any(stops_clean$hour != 9)) {
  stop("Reading test failed: expected three Monday records at 9 AM.")
}

# Test counts for an observed slot and an empty slot.
counts <- count_stops_by_time(stops_clean)
monday <- counts[counts$day == "Mon", ]

count_at_9 <- monday$n_stops[monday$hour == 9]
count_at_10 <- monday$n_stops[monday$hour == 10]

if (nrow(counts) != 168 ||
    length(count_at_9) != 1 || count_at_9 != 3 ||
    length(count_at_10) != 1 || count_at_10 != 0) {
  stop("Count test failed: expected 168 slots, with 3 stops at 9 AM and 0 at 10 AM on Monday.")
}

# Test the outcome denominators and rates.
outcomes <- summarize_stop_outcomes(stops_clean)

if (nrow(outcomes) != 1 ||
    outcomes$n_stops != 3 ||
    outcomes$n_with_outcome != 2) {
  stop("Outcome test failed: expected one slot with 3 stops and 2 reported outcomes.")
}

if (is.na(outcomes$arrest_rate) || is.na(outcomes$citation_rate) ||
    outcomes$arrest_rate != 0.5 || outcomes$citation_rate != 0.5) {
  stop("Rate test failed: expected both rates to be 0.5.")
}

message("All police stop function tests passed.")