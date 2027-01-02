# Adversarial findings · exploratory, V14.0
Mihai-Bogdan Simion — Founder and Concept Originator. Protocol freeze 907b103. Numerical source [summary](summary.json), [job log](jobs.jsonl), [semantic log](neural.jsonl), [methods](METHOD.md). Letter assignments differ from V13.

## What went wrong
At cap ten the journal ignoring expiry A reached 424 correct with 256 errors and 40 abstentions. H reached 221 correct with four errors and 495 abstentions. An assertion-only count rewards aggressive guesses. A and G (424 correct each) exceeded every expiry-aware arm by this criterion. They also incurred the most errors. At equal 5 ms per job, Lite and E reached 334 correct versus H's 279. H left 212 ticks unfinished. No basis for broad superiority. C beat H at caps 3 and 5. E and Lite had equal correct totals in every mode in this sample. The simpler expiry journal B did not tie H across conditions. Keep Lite as a distinct comparator.

## Registered tests
Differences are per job with descriptive stratified paired bootstrap intervals. Inference is limited to constructed scenarios. No time-series independence or general statistical power assumed.

|Hypothesis|Result under the frozen rule|Interpretation|
|---|---|---|
|14.1|Supported, 4.233 [3.900,4.533]|A minus B wrong carryovers following a flip. 128 versus 1 total. Proxy includes repeated guesses. A read 67 times, B 300. This estimates the policy change including its effect on reads.|
|14.2|Supported, 1.700 [1.333,2.067]|198 versus 147 correct H vs B with exactly ten reads per job on identical ticks. Which bits were read still differed.|
|14.3|Inconclusive, 0 [−0.5,0.5]|H vs C on the six dependency/conflict tasks at cap ten.|
|14.4|Supported by construction|Four distinct fixture labels. No empirical discovery or calibration claim.|
|14.5|Pilot criterion met|11/18 advised vs 8/18 unaided, 5/6 stable triples in both. Only three semantic cases.|
|14.6|Scenario criterion met, 2.4 [1.67,3.07]|Synthetic units saved per job H vs B after stipulated overhead. No measured economic advantage.|

## Economics
At cap ten B incurred 1947 units, H 1835. With s=10 and r=1/job, G(30)=72. In ascending seed order the first positive prefix is N=4. This accounting order is arbitrary. The result disappears at total surcharge ≥112. H took 127.12 ms aggregate vs 14.90 ms for B (rounded), including simulated retrieval, updates and validation. Machine timings include scheduling noise. Setup, human labor, real error recovery, cash and energy remain unmeasured. No empirical break-even estimate. Prices do not convert milliseconds to money. At 60 units per job H reached 258 correct vs B 164 and G 314. Incomplete rows are retained. Only A and G attain the target mean of at least 12 correct in full-length modes, cheapest at 2129 and 2221 aggregate units respectively. Pareto in the JSON uses unadjusted synthetic costs and correct counts, excluding truncated modes. Error weighting changes that frontier.

## Neural negative controls
Order counts without advice were 5/7/6, with advice 7/6/5. Both had zero invalid outputs under the grammar. Wrong answers 10 and 7. Changing wording changed 2/9 and 1/9 answers. Median latency 5.61 and 6.07 seconds, total 127.33 and 162.56 seconds, 933 and 1005 tokens. Server timings include uncontrolled device activity. This compares the same model on advice that supplies the exact projection against unaided entailment. It does not show learning or a MIDE-specific effect. There is no comparison to another correct adviser. Balanced aggregate positions cannot rule out conditional bias. The V13 model, answer format and tasks differed.

## V15
Freeze independent sensor noise and richer worlds where D's partitions differ. Compare equal proof quality and equal abstention costs, vary price ratios, hold the bit queries fixed, test observer pairs on identical hidden histories and independent device repetitions. Add a plain Boolean adviser and sham advice to held-out semantic problems. External replication remains open.
