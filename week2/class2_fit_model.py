def class2_fit_model(tbl):
    # this function takes an input table of data, fits a logistic regression
    # based on the data inside, and returns a table of pvalues and regression
    # coefficients, along with a boolean variable that says whether this model
    # is preferred to a null model with only a constant
    # we assume that the needed columns are present in the input table
    
    ## preparation
    import statsmodels.formula.api as smf
    import pandas as pd
    tbl['subj'] = tbl['subj'].astype('category')
    tbl['prosocial'] = tbl['prosocial'].astype('int')

    ## fit current model
    f = 'prosocial ~ C(subj) * reward'
    fitc = smf.logit(formula = f, data = tbl).fit()
 
    ## fit null model
    f = 'prosocial ~ 1'
    fitn = smf.logit(formula = f, data = tbl).fit()
    
    ## compare BIC
    ispreferred = fitc.bic < fitn.bic
    
    ## return 
    coef_p = {'params': fitc.params, 'p-values': fitc.pvalues}
    coef_p = pd.DataFrame(data = coef_p)
    
    return coef_p, ispreferred



