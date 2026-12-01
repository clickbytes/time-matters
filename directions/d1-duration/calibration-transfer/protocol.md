# Frozen comparison for D1-031

Use the 100 integer seeds 1 through 100 inclusive with the original
benchmark generator and the D1-029 allocation of calibration shots. The
discovery seed 20261201 is excluded. Reconstruct the accepted family from
all 775 candidates separately for each seed. Compare only steps 265 and
538 at 26,249 independent moving shots. Use the D1-030 equal-tail rule.

The primary paired outcome is the change, 538 minus 265, in the minimum
over accepted candidates of the probability of a nonempty interval of
width at most six. Include every family whose initial width exceeds six.
Report empty and already narrow families separately. A difference within
1e-12 counts as a tie. Record both scores and the initial crossing range
for every eligible seed. Give the median difference, the observed frequency
of wins and a two-sided exact 95% binomial interval on that frequency.
Support for transfer requires its lower endpoint to exceed one half. This
criterion concerns the frequency of improvement under the simulated count
model. It does not impose a minimum absolute success probability.
