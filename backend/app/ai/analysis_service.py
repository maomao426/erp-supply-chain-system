from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.sale import Sale
from app.models.purchase import Purchase
from app.models.finance import Finance


class AIAnalysisService:

    @staticmethod
    def get_business_data(
        db: Session
    ):

        # ================================
        # 销售数据
        # ================================

        total_sales = (
            db.query(
                func.coalesce(
                    func.sum(Sale.amount),
                    0
                )
            )
            .scalar()
        )

        sales_count = (
            db.query(Sale)
            .count()
        )


        # ================================
        # 采购数据
        # ================================

        total_purchases = (
            db.query(
                func.coalesce(
                    func.sum(Purchase.amount),
                    0
                )
            )
            .scalar()
        )

        purchase_count = (
            db.query(Purchase)
            .count()
        )


        # ================================
        # 财务数据
        # ================================

        total_income = (
            db.query(
                func.coalesce(
                    func.sum(Finance.amount),
                    0
                )
            )
            .filter(
                Finance.type == "income"
            )
            .scalar()
        )


        total_expense = (
            db.query(
                func.coalesce(
                    func.sum(Finance.amount),
                    0
                )
            )
            .filter(
                Finance.type == "expense"
            )
            .scalar()
        )


        # ================================
        # 转换 Decimal
        # ================================

        total_sales = float(
            total_sales or 0
        )

        total_purchases = float(
            total_purchases or 0
        )

        total_income = float(
            total_income or 0
        )

        total_expense = float(
            total_expense or 0
        )


        # ================================
        # 余额
        # ================================

        balance = (
            total_income -
            total_expense
        )


        # ================================
        # 销售 / 采购比例
        # ================================

        purchase_sales_ratio = 0

        if total_sales > 0:

            purchase_sales_ratio = (
                total_purchases /
                total_sales
            )


        # ================================
        # 财务健康度
        # ================================

        financial_health = "正常"

        if total_expense > total_income:

            financial_health = "风险"

        elif total_expense > 0:

            expense_ratio = (
                total_expense /
                total_income
            )

            if expense_ratio > 0.8:

                financial_health = "关注"


        return {

            "sales": {

                "total_amount":
                    total_sales,

                "order_count":
                    sales_count,

            },

            "purchases": {

                "total_amount":
                    total_purchases,

                "order_count":
                    purchase_count,

            },

            "finance": {

                "total_income":
                    total_income,

                "total_expense":
                    total_expense,

                "balance":
                    balance,

                "health":
                    financial_health,

            },

            "analysis": {

                "purchase_sales_ratio":
                    round(
                        purchase_sales_ratio,
                        2
                    ),

            }

        }