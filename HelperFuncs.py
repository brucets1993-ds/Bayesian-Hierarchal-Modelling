import numpy as np

from scipy.stats import invgamma

def run_manual_gibbs(scores, school_indices, incomes, headcounts, n_iter=5000):
    n_schools = len(np.unique(school_indices))
    n_obs = len(scores)
    
    X_mother = np.column_stack([
        np.ones(n_schools), 
        incomes, 
        headcounts, 
        headcounts**2
    ])
    
    theta = np.zeros(n_schools) + np.mean(scores)
    gamma = np.zeros(4)
    sigma2 = np.var(scores)
    tau2 = 1.0             
    
    trace_gamma = np.zeros((n_iter, 4))
    trace_theta = np.zeros((n_iter, n_schools))
    
    for i in range(n_iter):
        for j in range(n_schools):
            school_data = scores[school_indices == j]
            n_j = len(school_data)
            
            mother_pred = X_mother[j] @ gamma
            
            prec_data = n_j / sigma2
            prec_mother = 1 / tau2
            post_var = 1 / (prec_data + prec_mother)
            
            post_mean = post_var * (prec_data * np.mean(school_data) + prec_mother * mother_pred)
            theta[j] = np.random.normal(post_mean, np.sqrt(post_var))
            
        V_inv = X_mother.T @ X_mother
        V = np.linalg.inv(V_inv)
        gamma_hat = V @ X_mother.T @ theta
        gamma = np.random.multivariate_normal(gamma_hat, V * tau2)
        
        residuals_students = scores - theta[school_indices]
        shape_s = n_obs / 2
        scale_s = np.sum(residuals_students**2) / 2
        sigma2 = invgamma.rvs(shape_s, scale=scale_s)
        
        residuals_mother = theta - (X_mother @ gamma)
        shape_m = n_schools / 2
        scale_m = np.sum(residuals_mother**2) / 2
        tau2 = invgamma.rvs(shape_m, scale=scale_m)
        
        trace_gamma[i] = gamma
        trace_theta[i] = theta
        
    return trace_gamma, trace_theta


def generate_school_data(n):
    head_counts = np.random.randint(400,2000,(n,)) #head count of each school
    incomes = np.random.randn(n)*12+60 #average income of each school in thousands
    school_indices = np.concat([[i]*h for i,h in enumerate(head_counts)])
    actual_school_mu = np.random.randn(n)#We assume that the schools do have a real impact, and this value reflects that impact

    #the values below were arbitrarily chosen as modelling choices
    head_count_mu = .01
    head_count_squared_mu = -7.5e-6
    income_mu = .2
    base_mu = 65
    sigma_sq = 5


    #following the formula we gave above, we create the actual test scores for each school
    test_scores = np.concat([[np.random.randn()*sigma_sq+(base_mu+income_mu*i+head_count_mu*h+head_count_squared_mu*h**2+school) for _ in range(h)] 
                            for i,h,school in zip(incomes, head_counts, actual_school_mu)])
    return test_scores, head_counts, incomes, school_indices, actual_school_mu