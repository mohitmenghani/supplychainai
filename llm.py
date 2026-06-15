import time

try:
    from vllm import LLM, SamplingParams
    VLLM_AVAILABLE = True
except ImportError:
    VLLM_AVAILABLE = False


class ExecutiveAgent:
    """
    Executive reasoning layer.
    """

    def __init__(
        self,
        model_name="Qwen/Qwen2.5-7B-Instruct",
    ):

        self.model_name = model_name
        self.llm = None

        if VLLM_AVAILABLE:
            try:
                print(
                    f"Loading {model_name}..."
                )

                start = time.time()

                self.llm = LLM(
                    model=model_name,
                    tensor_parallel_size=1,
                    gpu_memory_utilization=0.85,
                    trust_remote_code=True,
                )

                print(
                    f"Qwen loaded in "
                    f"{time.time()-start:.1f}s"
                )

            except Exception as e:

                print(
                    f"vLLM initialization failed: {e}"
                )

                self.llm = None

    def build_prompt(
        self,
        recommendation,
    ):
        """
        Create executive prompt.
        """

        strategy = recommendation.get(
            "strategy",
            "HYBRID",
        )

        service = recommendation.get(
            "service_level",
            98,
        )

        cost = recommendation.get(
            "cost",
            70000,
        )

        delay = recommendation.get(
            "delay_days",
            1,
        )

        return f"""
You are a senior supply chain executive advisor.

A disruption has occurred.

Recommended Strategy: {strategy}
Service Level: {service}%
Expected Cost: ${cost:,}
Delay: {delay} day(s)

Provide:
1. Executive summary.
2. Why this strategy was selected.
3. Immediate next actions.

Keep the response concise,
professional, and actionable.
"""

    def generate(
        self,
        recommendation,
    ):
        """
        Generate executive explanation.
        """

        prompt = self.build_prompt(
            recommendation
        )

        # -------------------------
        # Qwen via vLLM
        # -------------------------

        if self.llm is not None:

            try:

                params = SamplingParams(
                    temperature=0.2,
                    top_p=0.9,
                    max_tokens=200,
                )

                outputs = self.llm.generate(
                    [prompt],
                    params,
                )

                return (
                    outputs[0]
                    .outputs[0]
                    .text
                    .strip()
                )

            except Exception as e:

                print(
                    f"Generation failed: {e}"
                )

        # -------------------------
        # Demo-safe fallback
        # -------------------------

        return self.fallback_response(
            recommendation
        )

    def fallback_response(
        self,
        recommendation,
    ):
        """
        Used if Qwen is unavailable.
        """

        strategy = recommendation.get(
            "strategy",
            "HYBRID",
        )

        service = recommendation.get(
            "service_level",
            98,
        )

        cost = recommendation.get(
            "cost",
            70000,
        )

        delay = recommendation.get(
            "delay_days",
            1,
        )

        return (
            f"The {strategy} strategy is "
            f"recommended because it balances "
            f"service continuity ({service}%), "
            f"operational cost "
            f"(${cost:,}), and recovery speed "
            f"({delay} day delay). Immediate "
            f"actions include reallocating "
            f"inventory, coordinating with "
            f"alternate suppliers, and closely "
            f"monitoring affected SKUs."
        )