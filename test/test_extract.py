import pandas as pd
from src.extract import Extraction
import pytest
import requests

# python -m pytest test/test_extract.py -v

# Test de extract_fred respuesta de la API utilizando mock
def test_extract_fred(mocker):

    
    respuesta_fred = {
        "observations": [
            {"date": "2026-01-01", "value": "100.5"},
            {"date": "2026-01-02", "value": "101.2"},
            {"date": "2026-01-03", "value": "."}
        ]
    }

    
    mock_get = mocker.patch("src.extract.requests.get")

    
    mock_get.return_value.json.return_value = respuesta_fred

    
    extractor = Extraction()

    resultado = extractor.extract_fred(
        observation_start="2026-01-01",
        observation_end="2026-12-31",
        series_id="DGS10",
        fred_api_key="fake_api_key"
    )

    
    assert isinstance(resultado, pd.DataFrame)

    assert resultado["value"].iloc[0] == 100.5
    assert resultado["value"].iloc[1] == 101.2
    assert pd.isna(resultado["value"].iloc[2])

   
    mock_get.assert_called_once()


# Test de extract_fred manejo de errores
def test_extract_fred_http_error(mocker):

    
    mock_get = mocker.patch("src.extract.requests.get")

    
    mock_get.return_value.raise_for_status.side_effect = (
        requests.exceptions.HTTPError("404 Not Found")
    )

    extractor = Extraction()

    with pytest.raises(RuntimeError, match="HTTP error occurred"):
        extractor.extract_fred(
            observation_start="2026-01-01",
            observation_end="2026-12-31",
            series_id="DGS10",
            fred_api_key="fake_api_key"
        )