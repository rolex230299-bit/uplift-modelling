
# Marketing Uplift Modelling: Email Targeting

Which customers should receive a marketing email? A response model finds people likely to visit. An uplift model finds people who visit **because of** the email.

<img width="1333" height="821" alt="Screenshot" src="https://github.com/user-attachments/assets/9237d5cb-0a30-411f-abe9-4c00038bfa21" />

## Data

Hillstrom email marketing experiment: 64,000 customers randomly assigned to a men's email, a women's email or no email. The outcome used here is a website visit.

## A/B test

- No sign of sample ratio mismatch (p = 0.90); largest standardised mean difference was 0.014.
- Men's email: +7.66 points in visit rate (95% CI 7.00 to 8.32).
- Women's email: +4.52 points (95% CI 3.89 to 5.16).

The women's email effect differed sharply by past purchases (7.31 points for buyers of women's items, 1.11 for others), so modelling focused on women's email vs no email. This choice was made after looking at the full dataset, including rows later used for testing.

## Models

Compared response models, S-learner, T-learner and class transformation using 5-fold cross-validation over 10 seeds. Class transformation with logistic regression was selected before the test set was evaluated.

## Test results (30% hold-out, about 12,800 customers)

| Model | Qini | Uplift in top 30% |
| --- | --- | --- |
| Class transformation | 0.074 | 7.51 points |
| Response (logistic) | 0.032 | 7.46 points |
| Response (LightGBM) | 0.031 | 6.86 points |

- Bootstrap 95% intervals for the Qini difference against both response models were above zero.
- Emailing the top 50% captured about 89% of the campaign's extra visits.

## Limitations

- At 30% targeting, class transformation and the logistic response model are practically tied.
- Test Qini (0.074) was higher than the cross-validation mean (0.052), so this split may be favourable.
- Profit figures rest on assumed values ($1.00 per extra visit, $0.03 per email).
- The outcome is visits, not purchases.

## Run

```bash
pip install -r requirements.txt
python -m streamlit run app/streamlit_app.py
```

## 👤 Author
Bimal Deep Final-year, Department of Materials Science and Engineering, IIT Kanpur
