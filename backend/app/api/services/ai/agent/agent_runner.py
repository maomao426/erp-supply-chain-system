from sqlalchemy.orm import Session

from app.api.services.ai.analysis_service import (
    AIAnalysisService
)

from app.api.services.ai.agent.agent_service import (
    AIAgentService
)


class AIAgentRunner:
    """
    AI Agent 执行器

    流程：

    ERP数据
       ↓
    AIAnalysisService
       ↓
    AIAgentService
       ↓
    AI建议
    """

    @staticmethod
    def run(
        db: Session
    ):

        # 获取ERP业务数据

        business_data = (
            AIAnalysisService
            .get_business_data(db)
        )


        # AI分析

        advice = (
            AIAgentService
            .generate_advice(
                business_data
            )
        )


        return {

            "business_data":
                business_data,

            "advice":
                advice
        }