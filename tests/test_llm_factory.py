from frameworks.shared.llm_factory import LLMFactory


def test_factory():

    print()

    print("Provider :", LLMFactory.provider())

    print("Model :", LLMFactory.model_name())

    print("Temperature :", LLMFactory.temperature())

    print("Max Tokens :", LLMFactory.max_tokens())

    print()

    print(LLMFactory.configuration())


if __name__ == "__main__":
    test_factory()
