# Community listening session

Assign each listener an anonymous ID. Shuffle the available records and give
each listener several tracks. Keep the DNA, decoder release and assignment order
so the same session can be replayed. Review the M1 1,000-DNA quality report and
audition the outliers before recruiting.

For every track, record its DNA, a listenability rating (1–5) and whether the
listener reached the end. Ask each listener once if they would mint a record.
Ask which track they liked most and least and why. After remix or ensemble,
ask whether each feature changes their interest in collecting.

Publish the number of listeners, unique tracks and ratings. Compute the overall
mean rating, the fraction of unique tracks with a mean rating at most 2, and the
fraction of listeners answering yes to minting. Also report missing responses
and how many ratings each track received. Targets are 3.5/5, at most 10%, and
at least 30%, respectively. Publish actual outcomes, including missed targets.
Summarize recurring comments and identify any changes made in response.

No listener responses have been collected in this repository.

Save one JSON object per listener in an array. Each object contains a unique
anonymous string `listener`, a boolean or null `wouldMint`, and a `tracks`
array with `dna`, integer `rating` and boolean `finished` per entry.
Free-text answers can be stored alongside these fields with permission. Run
`python3 reports/m4/listening.py responses.json` from the repository root.
The minting fraction uses answered responses as its denominator and reports the
number of missing answers separately.
