---
name: isa-18-2-alarms
description: Rationalises alarms following ISA-18.2 and IEC 62682, with cause, consequence, response, priority, limit, deadband and delay. Use when building an alarm matrix or HMI, or when operators ignore the horn.
---
# Alarms that ask for action

Cut-off rule: if the operator has nothing to do, it isn't an alarm. It goes to the history or to the status screen.

## Standard
ANSI/ISA-18.2-2016 and IEC 62682. In 2026 there was a proposal to align ISA with IEC 62682:2025. Confirm the current edition before citing it in a contract.

## Inputs
- List of variables with range, normal value and equipment limit.
- Process speed: how long it takes to leave normal and reach damage.
- Who responds, on which shift and where the screen is.
- Existing interlocks, from the cause and effect matrix.

## Step by step
1. Write the philosophy: priorities, colours, who changes a limit and how it is recorded.
2. For each candidate, answer: cause, consequence if nobody acts, operator action, time available.
3. Cut whatever has no action. Also cut the repeated alarm that results from another.
4. Priority by consequence and time. Many "high" alarms are the same as none.
5. A limit between normal and the interlock, with time to act.
6. Deadband and delay. Common starting point: 1 % of range for temperature, 5 % for level and flow. Adjust with real data.
7. Suppress by state: a stopped pump doesn't raise low flow.
8. Measure after start-up: per day, per hour, floods and alarms standing for more than 24 h.

## Calculation: glycol temperature, TT-205, −20 to 40 °C
- Operating at −4 °C (assumption). High alarm at 0 °C, with a 10 min delay to ride through defrost.
- 0 °C in the signal: 4 + 16 × (0 + 20)/60 = 9.33 mA.
- Deadband of 1 % of range: 0.6 °C. The alarm returns to normal at −0.6 °C.
- Action: check the chiller and pump P-201. With the chiller in fault only the fault sounds; the temperature is suppressed for 30 min.

## Targets per operator
About 150 per day is acceptable and 300 is the most that can be managed. More than 10 in 10 minutes counts as a flood. If a power failure releases 60 alarms at once, the plant already starts out with a flood.

## Site traps
- A communication failure alarm followed by 12 out-of-range alarms.
- A limit copied from the interlock: alarm and trip arrive together.
- A horn whose acknowledgement erases the record.
- An operator changes a limit on the screen with no password and no record.

## Reject if
- The "operator action" column says "check" and nothing else.
- All alarms have the same priority.
- Deadband and delay are missing.
- An alarm was used in place of protection for a serious risk.

## In the program
- Checks: that the cause and effect matrix sheet exists, if it is in the plan, and that the I/O points are connected.
- Doesn't check: limit, priority, delay, response and number of alarms.

## Needs a person
A rationalisation meeting with operation, process and maintenance. Limits are tuned in the plant and approved by whoever answers for the process.
