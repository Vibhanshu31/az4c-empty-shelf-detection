from shelf.restock import restock


def sample_planogram():
    return {
        "shelf_0001.jpg": {
            "location": "Aisle 1, bay 1",
            "shelves": [
                {
                    "shelf": 1,
                    "y1": 0,
                    "y2": 100,
                    "sections": [
                        {"x1": 0, "x2": 100, "product": "Tea"},
                        {"x1": 100, "x2": 200, "product": "Biscuits"},
                    ],
                },
                {
                    "shelf": 2,
                    "y1": 100,
                    "y2": 200,
                    "sections": [
                        {"x1": 0, "x2": 200, "product": "Soap"},
                    ],
                },
            ],
        }
    }


def test_counts_multiple_gaps_in_same_section():
    detections = {
        "shelf_0001.jpg": [
            {"label": "gap", "box": [10, 10, 40, 40], "score": 0.9},
            {"label": "gap", "box": [50, 10, 80, 40], "score": 0.8},
        ]
    }

    result = restock(detections, sample_planogram())

    assert result == [
        "Aisle 1, bay 1, shelf 1: 2 gaps, restock Tea"
    ]


def test_ignores_low_confidence_gaps():
    detections = {
        "shelf_0001.jpg": [
            {"label": "gap", "box": [10, 10, 40, 40], "score": 0.49},
        ]
    }

    assert restock(detections, sample_planogram()) == []


def test_assigns_gaps_to_correct_products():
    detections = {
        "shelf_0001.jpg": [
            {"label": "gap", "box": [10, 10, 40, 40], "score": 0.9},
            {"label": "gap", "box": [120, 10, 150, 40], "score": 0.9},
            {"label": "gap", "box": [20, 120, 50, 150], "score": 0.9},
        ]
    }

    result = restock(detections, sample_planogram())

    assert result == [
        "Aisle 1, bay 1, shelf 1: 1 gap, restock Tea",
        "Aisle 1, bay 1, shelf 1: 1 gap, restock Biscuits",
        "Aisle 1, bay 1, shelf 2: 1 gap, restock Soap",
    ]


def test_missing_image_returns_empty_list():
    result = restock({}, sample_planogram())

    assert result == []
