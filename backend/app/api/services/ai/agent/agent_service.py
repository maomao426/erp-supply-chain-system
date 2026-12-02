from typing import Dict, List
from app.api.services.ai.llm.llm_service import LLMService

class AIAgentService:
    """
    AI Agent 核心服务

    负责：
    1. 接收 ERP 业务数据
    2. 分析业务状态
    3. 生成经营建议
    """

    @staticmethod
    def generate_advice(
        business_data: Dict
    ) -> List[str]:


        llm_result = LLMService.generate_business_analysis(
    business_data
)

        return [
    llm_result
]
        advice = []

        sales = business_data.get(
            "sales",
            {}
        )

        purchases = business_data.get(
            "purchases",
            {}
        )

        finance = business_data.get(
            "finance",
            {}
        )


        sales_amount = sales.get(
            "total_amount",
            0
        )

        purchase_amount = purchases.get(
            "total_amount",
            0
        )

        income = finance.get(
            "total_income",
            0
        )

        expense = finance.get(
            "total_expense",
            0
        )


        # 采购分析

        if purchase_amount > sales_amount:

            advice.append(
                "当前采购金额高于销售金额，建议优化采购计划，降低库存资金占用。"
            )


        # 财务分析

        if expense > income:

            advice.append(
                "当前支出超过收入，存在现金流风险，需要关注成本控制。"
            )

        else:

            advice.append(
                "当前财务状态稳定，可以保持现金流健康。"
            )


        # 销售分析

        if sales_amount < purchase_amount:

            advice.append(
                "建议提升销售转化，提高库存周转效率。"
            )

        else:

            advice.append(
                "销售表现良好，可以考虑扩大市场规模。"
            )


        return advice