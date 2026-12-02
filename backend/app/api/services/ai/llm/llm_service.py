import requests

from app.config.settings import settings

class LLMService:
    """
    大模型调用服务

    当前支持:
    - OpenAI兼容接口
    - DeepSeek
    - 其他兼容OpenAI格式模型
    """


    @staticmethod
    def generate_business_analysis(
        business_data: dict
    ):

        api_key = settings.LLM_API_KEY

        api_url = settings.LLM_API_URL
        


        # 未配置模型时
        # 保留降级能力
        if not api_key or not api_url:

            return (
                "当前未配置大模型服务，"
                "使用本地AI分析模式："
                "建议关注采购金额、"
                "现金流以及销售增长。"
            )


        prompt = f"""
你是一名企业ERP经营分析专家。

请根据下面ERP业务数据进行分析：

{business_data}

要求：

1. 分析当前经营状态
2. 找出潜在风险
3. 给出3条可执行建议

输出中文分析报告。
"""


        response = requests.post(

            api_url,

            headers={
                "Authorization":
                f"Bearer {api_key}",

                "Content-Type":
                "application/json"
            },

            json={

                "model":
                 settings.LLM_MODEL,

                "messages":[
                    {
                        "role":
                        "user",

                        "content":
                        prompt
                    }
                ]

            },

            timeout=30

        )


        result = response.json()


        print("DeepSeek返回:")
        print(result)


        # DeepSeek接口异常处理
        if "error" in result:

           return (
        "大模型调用失败："
        + result["error"].get(
            "message",
            "未知错误"
            )
        )


        content = (
    result
    .get("choices", [{}])[0]
    .get("message", {})
    .get("content", "")
        )


        if not content:

            return "大模型未返回有效分析结果"


        return content