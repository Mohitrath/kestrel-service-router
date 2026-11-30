# Submission form • private evaluator copy

**What did you build, and what business outcome does it move?**  
A local service recommends the first team for an appliance request and tells a desk employee when to clarify. It put 149 more of 2,135 recent requests with the team that ultimately closed them than the vendor did. At the same quarterly volume, that represents ₹3.37 lakh/year in handling capacity plus a ₹3.20 lakh licence if retired, or ₹6.57 lakh gross before operating and review costs.

**What score do you expect on the hidden outcomes, on which metric, and why?**  
83.7% top-one accuracy against the current name of the team that closed the case. Every one of the 2,178 submitted rows counts, including review cases. The newest chronological holdout scored 1,786/2,135, and the preceding quarter scored 1,825/2,168. This metric measures whether the first suggestion reaches the eventual owner.

**How do you know it works?**  
Train on cases already closed before April, then replay April–June using intake fields only. Overall error was 349/2,135 (16.3%). Of 1,662 direct suggestions, 61 were wrong. Of 473 flagged suggestions, 288 were wrong. Vague callback messages and messages with competing requests caused trouble. All 2,178 CSV decisions were independently replayed through the HTTP endpoint and matched.

**Did you change, narrow, or push back on the ask?**  
Yes. Tanmay’s email and the field definitions showed that team_label recorded the incumbent bot’s choice. A copycat cleared the requested 90% bar at 93.7% agreement but only 76.3% reached the closer. I switched the target, kept a forced-choice submission, and narrowed the live recommendation to a supervised pilot with clarification on uncertain cases.

**What is wrong with the handoff?**  
A closer can differ from the right first owner when a customer has multiple jobs. Explicit English issue cues can miss paraphrases, negation and regional-language requests. The system still returns a guessed team on unclear messages. Human review cost and impact have not been measured. This local prototype does not dispatch to the CRM. Policy §10 also restricts publication of the request-level predictions, so the complete repository is for private review.

**What did you deliberately leave out?**  
Paid model calls, automatic technician booking and live queue writes. The largest observed error group needed clarification. I prioritised a time-based evaluation, employee reasons and a verified batch file.

**Anything nobody asked for?**  
A clarification flag, a break-even review cost and an audit of historic queue load. Billing received 331 assignments but closed 255 cases in the latest quarter. Installs & Demo received 230 but closed 321. Using vendor arrivals to plan staffing could move people in the wrong direction.

**What did you use AI for? What cost and what did you discard?**  
OpenAI Codex (GPT-6) assisted with interpreting the pack, writing and running the Python code, evaluation, documentation and demo production. Local scikit-learn trained the routing model. The running service makes no generative-AI calls. No separately metered API charges or paid hosting were incurred; subscription and human time are excluded. Bot imitation was discarded. A closure-trained word model got four more recent cases right but was set aside for simpler serving and traceable reasons. A browser recording attempt failed because the Chromium binary was missing. The supplied narrated recording captures a real local API terminal session with invented examples and synthetic speech.

**Public Google Drive link / three-minute recording**  
Upload Walkthrough.mp4 to your Google Drive, enable link viewing, and paste its public viewer URL here. A Google Drive URL has not been issued.

**Three things the Monday owner needs to know**  
1. Run python app.py, open localhost:8000 and use the review flag before dispatch. No key or package install is required.
2. Measure first-route agreement with the eventual closer and record transfer count, extra contacts and minutes spent clarifying. Keep the vendor available during the pilot.
3. Keep the evaluator repository private. Rebuild only from approved exports and use the same team aliases and as-of cutoffs. The public demo is a separate, illustrative edition.

**Honest hours spent**  
0.13

**Public GitHub repo link**  
Publish the separate public-demo source from the delivery ZIP in your GitHub account and paste its URL here. Give the evaluator the full private repository separately. Publishing the real request IDs with their routes would require written permission under policy §10. No public remote has been created.
