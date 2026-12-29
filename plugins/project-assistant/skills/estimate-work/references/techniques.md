# Estimation techniques

All figures are effort: working days for one person on the task full time.

## Which one to use

| Situation | Technique | Needs |
|---|---|---|
| Early idea, many items, little detail | T-shirt sizing | Finished work of each size |
| Similar work was done before | Analogous | One or more similar finished items |
| Repeated work you can count | Parametric | Finished work of that type, with counts |
| New work, and someone knows the field | Expert judgment | One or more people who have done it |
| Details are known, and accuracy matters | Bottom-up | A list of the parts |
| Real uncertainty, such as new technology | Three-point (PERT) | Best, likely and worst cases |

Move toward bottom-up and three-point as the project gets closer to starting. Early sizes are for choosing and ordering work, not for promising dates.

## How each one works

### Expert judgment

Ask people who have done similar work. Two or three people are better than one. Record who said what and what they assumed.

The script averages the answers and reports the lowest and highest. If they are more than 25% apart, ask each person what they are assuming before using the average. The highest number often comes from someone who has spotted a problem.

### Analogous

Start from the actual effort of similar finished work, then adjust for a known difference with a factor, such as 1.2 for "one more template". Every factor needs a reason. Quick, but only as good as the comparison. Ask what is different before accepting it.

### Parametric

Days for each unit × the number of units, such as 6 days for each email template × 2. The rate is the total days divided by the total units for that type of work. It suits repeated, countable work. It misleads when most of the effort is setup that happens once.

### Bottom-up

Estimate each part, then add them up. The most accurate and the slowest. The usual mistake is a missing part, so check for review, testing, fixes, setup, documentation and handover.

### Relative sizing (T-shirt sizes)

Compare tasks with each other instead of guessing days. Pick a finished piece of work that everyone remembers as the "M", then ask whether each new task is smaller, the same or larger.

The script turns a size into days using the middle value of finished work of that size. Sizes with no finished work can't become days. If a task is XL, split it.

### Three-point and PERT

Ask for three numbers:

- **Best (B):** everything goes right
- **Likely (L):** a normal run
- **Worst (W):** the problems you can reasonably imagine all happen, short of a disaster

| Formula | Calculation | Use when |
|---|---|---|
| PERT | (B + 4L + W) ÷ 6 | The likely case is trusted. The default |
| Triangular | (B + L + W) ÷ 3 | The likely case is itself uncertain |
| Spread | (W − B) ÷ 6 | To show how uncertain a PERT estimate is |

Example: 5, 8 and 15 days. PERT gives (5 + 32 + 15) ÷ 6 = 8.7 days, spread ±1.7.

Ask for the worst case first. People who start from the likely case tend to give a narrow range.

## From effort to schedule

Effort is not the same as time on the calendar. 5 days of effort from someone with half their time free takes 10 working days. The script divides effort by the share of time available and rounds up to a whole day.

Two people don't always halve the time. If a task will be shared, split it into tasks with one owner each and estimate those.
