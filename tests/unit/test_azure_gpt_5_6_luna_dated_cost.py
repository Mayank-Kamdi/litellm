import litellm


def test_azure_gpt_5_6_luna_dated_snapshot_model_info() -> None:
    info = litellm.get_model_info(
        model="gpt-5.6-luna-2026-07-09",
        custom_llm_provider="azure",
    )
    assert info["input_cost_per_token"] > 0
    assert info["output_cost_per_token"] > 0
