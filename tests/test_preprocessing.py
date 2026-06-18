from src.preprocessing.preprocess_pipeline import preprocess


def test_preprocess():

    text = "Water Supply is cut off for 3 days!!!"

    result = preprocess(text)

    assert isinstance(result, str)

    assert len(result) > 0

    print(result)