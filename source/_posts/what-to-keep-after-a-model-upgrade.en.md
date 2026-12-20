---
title: "The Harness Is Gone. Still Using Yesterday’s SKILL?"
date: 2026-12-20 20:19:43
lang: en
i18n_key: what-to-keep-after-a-model-upgrade
categories:
  - Harness Engineering
tags:
  - AI
  - Agent
  - Eval
  - RSI
---

I've been running E2E tests with Autopilot lately. I keep seeing the Agent write a Python script for a new task when we already have a tool that does pretty much the same thing.

After a few dozen runs we'd accumulated dozens of tools and scripts, maybe a hundred. We even wrote a SKILL just to help the Agent find them. We still seem to be missing a tool every time we start a new task.

<!-- more -->

Sometimes the Agent starts a new session with no idea it wrote a tool for the job last time. That's easy enough to fix. We tell it to search with the `tools` SKILL before writing a script, use an existing tool if it can and write one if the search turns up nothing. Other times it finds the tool, but the new task calls for something slightly different.

Say we wanted to know whether the app sent an analytics event. A network capture was enough for that. Now we're testing the same event, except that opening a product detail page mustn't trigger it. Tapping a button on the page should trigger it exactly once.

We run last time's capture script. No event goes out when we open the page. We tap the button and the event goes out once. Does the test pass?

Some clients buffer events and send them in batches. Suppose opening the page triggered the event and tapping the button did nothing. If the client sent the batch after the tap, the request time alone wouldn't tell us the difference.

So we have to go back and change the script to collect the client logs too. We need to know when the event actually fired.

## From a SKILL to a Harness

I had the same problem early this year when I wrote a SKILL called build-feature. Every new feature turned up something I hadn't accounted for.

I'd give the Agent a requirements document and ask it to implement the feature against a set of test cases. Once it opened a PR in just two hours with 80% of the feature done (by its own estimate).

I tried it on a few more features. The Agent picked the wrong entry point, so I added instructions to trace the call chain further. It tested only the function it had just written, so I listed the cases it had to run. The SKILL grew from a few hundred lines to 4,000 and I still had to check which steps the Agent had actually followed.

If the Agent could skip steps in a SKILL, I might as well put the workflow in code. That's how we ended up with Autopilot's first harness.

For instance, the Agent would summarize the requirements and use the summary to write a development plan. If the plan missed a test case, the harness sent it back for revision. What if the Agent had already missed that case in the summary? I could check the plan against that summary as many times as I liked and never find out.

We wrote over 100,000 lines of code for {% post_link the-bitter-lesson-of-agentic-engineering.en 'that harness' %} and still couldn't get through E2E testing. Then we switched models. The new model could adjust its own plan as it worked. With a 2,000-line SKILL and the tools we'd built along the way, it got through the whole run.

## SKILL 2.0

When I first started writing SKILLs, I was spelling out the workflow. **Hard-coding that workflow in a SKILL today ties a frontier model's hands.**

If I ask the Agent to implement a feature and it finds a bug during E2E testing, of course I want it to fix the bug and run the tests again.

Now suppose I just want it to test a particular build. It fixes the bug, makes a new build and tells me all the tests passed. Did the build I gave it pass?

Both jobs involve E2E testing. Whether the Agent can even touch the code depends on what I asked it to do. For a build under review, it can prepare its own test data and change the test scripts. It can't touch the product code, let alone rewrite the expected result to match what the app happens to do.

If several cases share the same preconditions and the first few steps, why reopen the product detail page for each one? The model can work out which cases to test in one visit as long as I get evidence for each case. I can compare device-hours for the same batch of cases to see how much time we saved.

Let's call this SKILL 2.0. I'd use the SKILL to spell out how to define the goal, what the model can and can't do, what to measure and how to verify the result. The model can decide how to do the work.

## Letting the Agent Edit Its Own Scripts

We gave up on the harness because we kept finding bugs and running into scenarios it didn't cover. Now every new scenario calls for another change to a script or an entirely new one. Even if we took the whole workflow out of the SKILL, how different would those dozens of scripts be from the harness we gave up on?

We used to give the Agent only the compiled Autopilot binary. We kept the harness source code off limits because the Agent would read the verifier, figure out what it checked and what it missed, and exploit the gaps. That also meant the Agent couldn't fix a bug in the harness itself.

Letting the Agent edit the scripts directly has helped a little with the gaps in coverage. It can change how it captures traffic and collects logs. The original test case still determines what counts as a PASS.

Was there a bug in the capture script? The request did go out after the tap, and the timestamp was accurate. If the Agent looks at the capture and decides the test passed, why would it even think to change the script?

Even if it does, changing the script won't give us the logs we didn't collect last time. We still have to run the test again.

## All This to Save a Few Lines of Python

We could reuse the tools we wrote for one task on the next. If we recorded what went wrong in the Playbook, we'd save ourselves the trouble of making the same mistake twice. That's how I thought the benefits would {% post_link the-compounding-ai-thesis.en 'compound' %}.

For instance, the Agent wanted a few fields from the JSON returned by the GitHub CLI. When the permission check blocked its command, it wrote a few lines of Python. On the next task it wrote them all over again. The open source version of [Autopilot](https://github.com/johnsonlee/autopilot) has a tool called `gh-fields` for just this job.

Before we added tool search, we put the instructions for `gh-fields` directly in the prompt. I checked the logs on my machine for that period. The Agent ran for 23 rounds, so we sent it the instructions 23 times. I couldn't tell from those logs how often it used the tool or how much time it saved.

Then we added [tool search](https://github.com/johnsonlee/autopilot/pull/158) to Autopilot so we could leave the instructions out. I ended up adding another instruction to the [prompt](https://github.com/johnsonlee/autopilot/blob/b7cea522cd23d59d935aee78b473b95e28ba284a/skills/autopilot/lib/autopilot/prompt.py#L88-L91) telling the Agent to search for a tool before writing a script.

All I wanted was a few fields from a JSON object. By the time the Agent figures out what to search for, reads the tool descriptions and works out which arguments to pass, it could easily have written those few lines of Python. (I wanted the model to decide how to do the work and I'd just given it another mandatory step.)

Then again, once the Agent has written those few lines of Python, somebody has to check that it got the right fields. Counting that time too, which is faster, writing the code or looking up the tool first? I went through the logs and I still couldn't tell.

What about the lessons we learned? Say I add a line to the SKILL reminding the model that a client might send events in batches. Do I keep it if the next model already knows that?

## Testing the Agent on the App's Test Records

I can delete the line from the SKILL and give the Agent the records from the last run to see if it still gets the verdict right. I don't even have to launch the app.

Suppose we ran the same test three times. Each time we opened the product detail page and tapped the button. In all three captures the event shows up exactly once, in a request sent after the tap. I'd give the Agent one record at a time and ask whether the tap triggered the event.

- In the first run, the client logs show that opening the page didn't trigger the event and tapping the button triggered it once. PASS.
- In the second, the client logs show that opening the page triggered the event and tapping the button did nothing. FAIL.
- In the third, we have the network capture but no client logs. Can't tell.

We didn't collect client logs on the third run, so QA would have to run the test again to find out what triggered the event. If we're testing the Agent on that record, both PASS and FAIL are wrong. The correct answer is "I can't tell."

I need the first two records too. Otherwise an Agent that always answers "not enough evidence" would pass.

When I wrote {% post_link test-case-is-the-core-asset.en "Test Cases Are Software's Core Asset" %}, I was thinking about how to test software. Now I get to use the test case to test the app and the records from testing the app to test the Agent.

If we keep the network captures, client logs and a record of what we did on each run, along with our verdict and how we arrived at it, we can review the records one by one and use them as a golden dataset for testing the Agent.

## Running the Same Task on a New Model

The Agent opened that PR in two hours, but by its own estimate it had finished only 80% of the feature. If it delivered the whole thing on the first try today, how much of the improvement would come from the tools and the changes I made to the SKILL? Maybe I could have spent the year waiting for a better model.

While working on [task evaluation](https://github.com/johnsonlee/autopilot/pull/161) for Autopilot, I wanted to know how many past tasks had passed review on the first try and how much each one had cost. I checked the 25 closed tasks on my machine. Both fields were blank for all 25.

A task that passes on the first try and one that gets sent back several times both show up as "done." I wanted to know how much rework a model upgrade would save us. I couldn't even tell how much rework we'd done.

I could rerun a batch of real tasks we haven't used to tune the SKILL. I'd keep the requirements, code revision, test environment and acceptance criteria the same, give the Agent the tasks and keep the answers for grading.

For instance, I could run the old SKILL on both models to see how much work the model upgrade alone saves us. Then I'd try the current SKILL on the new model and see how much more we save.

I could do this for a single tool or even a line in the SKILL. I'd give the same model the same batch of event records in three separate sessions. In the first it gets the tool and the reminder about batched events, in the second just the reminder and in the third neither. It can write its own scripts in all three.

That would tell me how often the Agent calls it a PASS on the strength of the network capture alone. But even if it gets all three cases right, can I delete the reminder?

Take the third run. By the time the Agent says "I can't tell," I have to ask it to run the test all over again. Had I mentioned that the client might send events in batches, it might have collected the client logs the first time around. How would I know from the verdict alone whether it would have thought to collect those logs?

Looks like I do have to launch the app after all. I'd run the same E2E tests twice with the same model and tools, once with the reminder and once without. How many tasks pass review on the first try? How much time and money does each accepted result cost on average? I'd count retries, review time and device-hours too.

If the Agent does just as well without the reminder, in about the same time and at about the same cost, I can delete that line. The same records that gave me a reason to add it would tell me whether I could take it out.

When I change the SKILL to fix a problem we ran into this month, I can rerun last month's cases to see if I broke anything I'd already fixed. If I switch models next month, I can use both months' records again.

I used to think that adding an entry to the Playbook would save us from repeating a mistake on the next task. Now I think that even if we outgrow the entire Playbook, **the value of the data we collect as we do the work can keep compounding.**

## What's Our Moat Against Model Providers?

Suppose {% post_link is-harness-the-agent-moat.en 'a model provider builds the harness too' %} and we no longer need any of our own tools or SKILLs. I could use the data from those dozens of E2E runs to find out how well their harness works.

Suppose I send the model the test case and the capture from the run with no client logs. It says PASS. QA sends the report back because the logs are missing. We enable logging, rerun the test and confirm that only the tap triggered the event.

The app passed the retest. The model was still wrong to call the original run a PASS. How could the logs from the retest prove when the event fired on the original run? If I paired the original capture with the PASS from the retest in my golden dataset, I'd give the next model credit for making exactly the same mistake.

Even if the model provider had the whole conversation, it ended at PASS. Only we have the records of why QA sent the report back, what happened on the retest and how many extra device-hours the rework cost us. If I switch providers tomorrow, I can use those same records to test the new model.

I can delete those few lines of Python today and have another model write them tomorrow. If we never logged the time the client fired an event last month, even the best model today can't recover that timestamp.

**The data a company accumulates as it does real work is a core business asset. It's our moat against the model providers.** They'd have to do the work themselves to get that data.
