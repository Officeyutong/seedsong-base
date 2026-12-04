"""Summarize anonymized listening responses supplied as a JSON array."""
import json
import re
import sys
from collections import defaultdict
from statistics import mean


def summarize(responses):
    ratings = defaultdict(list)
    listeners = set()
    decisions = []
    finished = []
    if not isinstance(responses, list):
        raise ValueError("Expected an array of listener responses")
    for listener in responses:
        identity = listener["listener"]
        if not isinstance(identity, str) or not identity.strip() or identity in listeners:
            raise ValueError("Each listener needs a unique anonymous ID")
        listeners.add(identity)
        choice = listener["wouldMint"]
        if choice is not None:
            if type(choice) is not bool:
                raise ValueError("wouldMint must be true, false or null")
            decisions.append(choice)
        heard = set()
        for track in listener["tracks"]:
            dna = track["dna"].lower()
            score = track["rating"]
            if not re.fullmatch("[0-9a-f]{64}", dna) or dna in heard:
                raise ValueError("Invalid or repeated DNA for the same listener")
            if type(score) is not int or not 1 <= score <= 5:
                raise ValueError("Rating must be an integer from 1 to 5")
            if type(track["finished"]) is not bool:
                raise ValueError("finished must be true or false")
            heard.add(dna)
            ratings[dna].append(score)
            finished.append(track["finished"])
    scores = [score for track in ratings.values() for score in track]
    return {
        "listeners": len(listeners), "uniqueTracks": len(ratings), "ratings": len(scores),
        "meanRating": mean(scores) if scores else None,
        "lowRatedTrackFraction": mean(mean(s) <= 2 for s in ratings.values()) if ratings else None,
        "willingToMintFraction": mean(decisions) if decisions else None,
        "unansweredMintQuestion": len(listeners) - len(decisions),
        "finishedFraction": mean(finished) if finished else None,
        "ratingsPerTrack": {dna: len(items) for dna, items in ratings.items()},
    }


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as source:
        print(json.dumps(summarize(json.load(source)), indent=2))
