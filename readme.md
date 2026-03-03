## Summary of Bayesian Hierarchal Modelling (BHM)

In BHM, we want to find the effects/impact a group/category has on a dependent variable, or more accurately, we want to estimate the parameters of the distribution from which these effects are drawn.

We can also have several features that impact the parameters. For example, suppose we want to estimate how various schools impact student's test scores. We could run a BHM model to estimate the effects of schools on test scores without taking into account any other factors. This approach models schools impact as:

$m \sim N(\mu , \sigma)$

Where $m$ is the impact of schools on test scores, but this implies that each school draws their individual $m$ from an identical distribution and would ignore many confounding variables. A better approach may be to incorperate additional variable:

$m_i \sim N(\mu_i, \sigma)$
$\mu_i \sim N(\mu_{base}+\mu_{x}*x_i+\mu_{h}*h_i+\mu_{h2}*h_i^2, \sigma)$

Where $\mu_{base}$ is the global impact of schools, $\mu_{x}$ is the impact of average income, $x_i$ is the average income of school i, $\mu_h$ is the impact of headcount, $h_i$ is the headcount of school i, $\mu_{h2}$ is the impact of headcount squared and $h_i^2$ is the squared headcount of school i.

A note of rational behind our modelling choices here is relevant. We choose to incorperate income as a variable because varying levels of income are all but assured to have an imnpact on test scores. A school in an affluent neighborhood may have relatively high test scores because students have access to private tudors and other resources that are unavailable in lower income areas. Head count may also have an impact, we include both head count and head count squared as a modelling choice to reflect the belief that extremes in head count likley have a negative impact. A school with only a few students may not have the resources that are shared amongst larger student bodies, and extremely large schools may suffer from over-crowding and other negative impacts. Including both head count and head count squared allows the model to have a positive impact on test scores with increasing head count up to a point after which the impact of increasing head count turns negative. This is a common technique used in modelling to account for these sort of relationships that start out positive, but eventually turn negative.
