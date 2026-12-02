from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.sale import Sale
from app.models.purchase import Purchase
from app.models.finance import Finance


class AIAnalysisService:

    @staticmethod
    def get_business_data(db: Session):

        total_sales = (
            db.query(func.coalesce(func.sum(Sale.amount), 0))
            .scalar()
        )

        sales_count = db.query(Sale).count()

        total_purchases = (
            db.query(func.coalesce(func.sum(Purchase.amount), 0))
            .scalar()
        )

        purchase_count = db.query(Purchase).count()

        total_income = (
            db.query(func.coalesce(func.sum(Finance.amount), 0))
            .filter(Finance.type == "income")
            .scalar()
        )

        total_expense = (
            db.query(func.coalesce(func.sum(Finance.amount), 0))
            .filter(Finance.type == "expense")
            .scalar()
        )

        total_sales = float(total_sales or 0)
        total_purchases = float(total_purchases or 0)
        total_income = float(total_income or 0)
        total_expense = float(total_expense or 0)

        balance = total_income - total_expense

        purchase_sales_ratio = 0

        if total_sales > 0:
            purchase_sales_ratio = total_purchases / total_sales

        financial_health = "正常"

        if total_expense > total_income:
            financial_health = "风险"
        elif total_income > 0:
            if total_expense / total_income > 0.8:
                financial_health = "关注"

        return {
            "sales": {
                "total_amount": total_sales,
                "order_count": sales_count,
            },
            "purchases": {
                "total_amount": total_purchases,
                "order_count": purchase_count,
            },
            "finance": {
                "total_income": total_income,
                "total_expense": total_expense,
                "balance": balance,
                "health": financial_health,
            },
            "analysis": {
                "purchase_sales_ratio": round(
                    purchase_sales_ratio,
                    2
                ),
            },
            "advice": [
    "当前采购金额高于销售金额，建议优化采购计划，降低资金占用。",
    "当前财务余额正常，可以保持现金流稳定。",
    "建议关注销售增长，提高库存周转效率。",
],
        }