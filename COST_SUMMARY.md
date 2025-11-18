# OpenAI API Cost Summary - Quick Reference

## 💰 Monthly Cost Estimates

| Scale | Users | Monthly Cost | Cost per User |
|-------|-------|--------------|---------------|
| **Small** | 100 | **$12.73** | $0.13 |
| **Medium** | 1,000 | **$127.27** | $0.13 |
| **Large** | 10,000 | **$1,272.70** | $0.13 |

### Cost Breakdown (All Scenarios)
- **ChatGPT API**: 83.8% (mostly gpt-4 for Live Talk)
- **Whisper API**: 6.3%
- **TTS API**: 9.9%

---

## 🎯 Key Findings

### Most Expensive Feature: Live Talk
- Uses **gpt-4** (expensive model)
- Costs **$0.021 per turn**
- Represents ~83% of total costs

### Cost Optimization Opportunity
If you switch Live Talk from `gpt-4` to `gpt-4o-mini`:
- **Savings**: ~98% reduction in Live Talk costs
- **New monthly costs**:
  - Small: $3.63 (saves $9.10)
  - Medium: $36.27 (saves $90.99)
  - Large: $362.73 (saves $909.97)

---

## 📊 Cost Per Feature

| Feature | Cost per Use |
|---------|--------------|
| Chat message | $0.0002 |
| Live Talk turn (gpt-4) | $0.021 |
| Live Talk turn (gpt-4o-mini) | $0.0003 |
| Exercise check | $0.0002 |
| Read-aloud practice | $0.0004 |
| Session summary | $0.0004 |

---

## 🔧 How to Use the Calculator

1. **Edit usage estimates** in `backend/cost_calculator.py`
2. **Run**: `python3 backend/cost_calculator.py`
3. **Or import** the functions in your own scripts

```python
from cost_calculator import calculate_total_cost

result = calculate_total_cost(
    chats=5000,
    live_talk_turns=5000,
    exercises=2000,
    read_aloud=3000,
    summaries=500
)

print(f"Total: ${result['total']:.2f}")
```

---

## ⚠️ Important Notes

1. **Pricing may change** - Check [OpenAI Pricing](https://openai.com/pricing/) regularly
2. **Actual usage may vary** - Monitor your OpenAI dashboard
3. **Set spending limits** - Configure in OpenAI dashboard to avoid surprises
4. **TTS caching** - Current estimate assumes 50% cache hit rate
5. **Volume discounts** - Available for high-volume usage (>$1000/month)

---

## 📈 Scaling Projections

Based on the calculator, costs scale linearly with usage:
- **~$0.13 per active user per month** (with gpt-4 for Live Talk)
- **~$0.04 per active user per month** (with gpt-4o-mini for Live Talk)

---

## 🚀 Next Steps

1. ✅ Review the detailed `COST_CALCULATOR.md` document
2. ✅ Run `python3 backend/cost_calculator.py` with your estimates
3. ✅ Set up OpenAI spending limits
4. ✅ Consider switching Live Talk to gpt-4o-mini to save costs
5. ✅ Monitor actual usage vs. estimates after launch

