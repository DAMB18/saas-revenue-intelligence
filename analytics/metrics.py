import pandas as pd

def mrr_waterfall(events: pd.DataFrame) -> pd.DataFrame:

    """Esta funcion recibe un DataFrame de eventos y devuelve un DataFrame 
    con la evolución mensual del MRR, incluyendo nuevas suscripciones, 
    expansiones, reactivaciones, contracciones y churn.
    
    Tenemos dos columnas de interes: churn_rate_pct y mrr_growth_pct. La primera nos indica el porcentaje de churn mensual,
    mientras que la segunda nos indica el porcentaje de crecimiento del MRR mensual."""

    df = events.copy()
    df["Month"] = df["event_date"].dt.to_period("M")
    monthly = df.groupby(["Month", "event_type"])["mrr_change"].sum()
    waterfall = monthly.unstack(fill_value=0)
    waterfall = waterfall[["new", "expansion", "reactivation", "contraction", "churn"]]
    waterfall = waterfall.rename(columns={
        "new": "new_mrr",
        "expansion": "expansion_mrr",
        "reactivation": "reactivation_mrr",
        "contraction": "contraction_mrr",
        "churn": "churn_mrr",
    })
    waterfall["net_new_mrr"] = waterfall.sum(axis=1)
    waterfall["ending_mrr"] = waterfall["net_new_mrr"].cumsum()
    waterfall["mrr_growth_pct"]= waterfall["ending_mrr"].pct_change()*100
    waterfall["churn_rate_pct"]= -waterfall["churn_mrr"]/waterfall["ending_mrr"].shift(1)*100
    return waterfall