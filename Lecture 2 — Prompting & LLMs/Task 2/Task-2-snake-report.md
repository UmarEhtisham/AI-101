# Snake Game — Development Report

**Tool:** Claude (Anthropic) · **Stack:** Single HTML file, Canvas + vanilla JavaScript (no dependencies).
*Note: edit any line below to match your own prompts/screenshots before submitting.*

## Prompt iterations

1. **"Build a basic Snake game in one HTML file — arrow keys, food, score, game over on collision."** Worked, but fast opposite key presses let the snake reverse into itself, and speed depended on the screen's refresh rate.
2. **"Fix the reversal bug and make speed frame-rate independent."** Added a direction queue that rejects reversals, and a fixed-timestep loop so it plays the same on any screen.
3. **"Add levels that speed up every few apples, a saved high score, and one feature with depth."** Added a timed amber bonus fruit (worth more, disappears fast) and a persistent best score.
4. **"Make it work on phones, respect reduced motion, give a clear non-default look."** Added swipe + on-screen controls, accessibility touches, and a "terrarium" theme.
5. **"With open walls the game can't really end — add hazards so dying is possible."** Added violet thorns that appear each level-up and kill on contact, fixing the unloseable open-walls mode.

## What worked well
- Describing the *symptom* ("fast presses kill the snake") got better fixes than naming a solution.
- One change per prompt — each result was easy to test and roll back.
- Asking for a specific theme avoided the generic neon look the AI defaults to.

## What did not work
- The first vague "build a snake game" prompt hid two bugs that only showed up in testing.
- Sound failed silently at first because browsers block audio until a user interaction.
- An AI edit once deleted a function header while adding a feature, causing a syntax error — caught by checking the console, not by trusting the output.

## How prompts improved
They shifted from *"what to build"* → *"what's broken"* → *"what to add"* → *"how it should feel."* Saying the symptom or desired experience, instead of the implementation, gave the strongest results.

## Challenges faced
- Stopping reversal-into-self (must block the move opposite the *last queued* turn, not just the current one).
- Frame-rate-independent speed (solved with a time accumulator).
- Self-collision logic while growing (the tail must be counted only when not growing).
- Giving open-walls mode a real way to end (solved with accumulating thorns).
- Verifying AI output actually runs instead of assuming it does.

## Deployment
Hosted on GitHub Pages. **Live link:** `[your URL here]`
