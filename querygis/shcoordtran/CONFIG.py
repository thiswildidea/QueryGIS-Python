import base64
class CONFIG:
    def __init__(self):
        self.a = {
          'sin': 0,
          'cos': 1,
          'abs': 2,
          'exp': 3,
          'tan': 4,
          'mod': 5,
          'rad': 6,
          'dfm': 7,
          'und': 8,
          'lbh': 9 
         }
        self.mt=[
        [
            [
                ['cmFk', 'cmFk'],
                ['c2lu', 'bW9k', 'bGJo', 'bW9k', 'cmFk', 'ZXhw', 'c2lu', 'dGFu', 'dGFu', 'c2lu', 'bW9k', 'dGFu']
            ],
            [
                ['Y29z', 'YWJz', 'bW9k'],
                ['bGJo', 'YWJz', 'dW5k', 'cmFk', 'dGFu', 'dGFu', 'YWJz', 'c2lu', 'c2lu', 'YWJz', 'cmFk', 'c2lu']
            ],
            [
                ['dW5k', 'dW5k'],
                ['ZGZt', 'ZGZt', 'dW5k', 'dGFu', 'Y29z', 'ZGZt', 'cmFk', 'dW5k', 'bW9k', 'ZGZt', 'ZGZt', 'dGFu']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'dW5k', 'YWJz', 'cmFk', 'c2lu', 'dGFu', 'dW5k', 'dW5k']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'ZXhw', 'c2lu', 'ZXhw', 'dW5k', 'bGJo', 'cmFk', 'ZGZt', 'dGFu']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'bW9k', 'ZGZt', 'YWJz', 'ZXhw', 'dGFu', 'bW9k', 'ZXhw']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'YWJz', 'c2lu', 'cmFk', 'Y29z', 'cmFk', 'cmFk', 'ZGZt', 'ZGZt']
            ]
        ],
        [
            [
                ['ZXhw', 'dGFu'],
                ['c2lu', 'ZGZt', 'YWJz', 'c2lu', 'cmFk', 'ZXhw', 'bW9k', 'Y29z', 'bW9k', 'YWJz', 'dGFu', 'bW9k']
            ],
            [
                ['Y29z', 'ZGZt', 'ZGZt'],
                ['YWJz', 'cmFk', 'Y29z', 'c2lu', 'cmFk', 'bW9k', 'Y29z', 'bGJo', 'cmFk', 'YWJz', 'bGJo', 'Y29z']
            ],
            [
                ['Y29z', 'YWJz', 'dGFu'],
                ['ZGZt', 'bW9k', 'YWJz', 'YWJz', 'YWJz', 'ZGZt', 'bGJo', 'YWJz', 'bW9k', 'Y29z', 'bW9k', 'bW9k']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'YWJz', 'dW5k', 'dGFu', 'YWJz', 'dGFu', 'cmFk', 'c2lu']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'ZXhw', 'bGJo', 'bGJo', 'Y29z', 'bW9k', 'Y29z']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'Y29z', 'bW9k', 'cmFk', 'Y29z', 'ZXhw', 'ZGZt', 'cmFk', 'c2lu']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'cmFk', 'dGFu']
            ]
        ],
        [
            [
                ['Y29z', 'Y29z', 'dGFu'],
                ['bW9k', 'cmFk', 'bGJo', 'YWJz', 'c2lu', 'dW5k', 'cmFk', 'bGJo', 'YWJz', 'ZXhw', 'dW5k', 'Y29z']
            ],
            [
                ['bW9k', 'bGJo'],
                ['dW5k', 'ZGZt', 'ZXhw', 'dGFu', 'c2lu', 'bGJo', 'dW5k', 'bW9k', 'Y29z', 'dGFu', 'cmFk', 'bW9k']
            ],
            [
                ['ZXhw', 'ZXhw'],
                ['ZXhw', 'Y29z', 'dW5k', 'dGFu', 'cmFk', 'dW5k', 'YWJz', 'c2lu', 'bGJo', 'Y29z', 'ZXhw', 'cmFk']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'bGJo', 'dW5k', 'bW9k', 'ZGZt', 'bGJo', 'cmFk']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'dGFu', 'YWJz', 'Y29z', 'ZXhw', 'ZGZt', 'Y29z', 'YWJz']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'ZXhw', 'dW5k', 'dGFu', 'dGFu', 'dW5k', 'bW9k', 'ZXhw']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'Y29z', 'ZXhw', 'YWJz', 'dGFu', 'YWJz', 'bGJo', 'ZXhw']
            ]
        ],
        [
            [
                ['ZGZt'],
                ['c2lu', 'ZXhw', 'dW5k', 'dW5k', 'ZXhw', 'cmFk', 'Y29z', 'dW5k', 'ZGZt', 'c2lu', 'dGFu', 'Y29z']
            ],
            [
                ['Y29z', 'YWJz'],
                ['c2lu', 'cmFk', 'bGJo', 'cmFk', 'c2lu', 'ZXhw', 'bGJo', 'dGFu', 'ZGZt', 'bW9k', 'bGJo', 'bGJo']
            ],
            [
                ['dW5k'],
                ['cmFk', 'YWJz', 'Y29z', 'bW9k', 'bW9k', 'ZXhw', 'bW9k', 'ZGZt', 'YWJz', 'dW5k', 'Y29z', 'dW5k']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'YWJz', 'bW9k', 'ZGZt', 'YWJz', 'ZXhw', 'Y29z', 'ZGZt']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'Y29z', 'YWJz', 'Y29z', 'ZXhw', 'Y29z', 'ZGZt', 'bW9k']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'dW5k', 'YWJz', 'c2lu', 'bW9k', 'ZGZt', 'dW5k']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'Y29z', 'ZXhw', 'c2lu', 'dW5k', 'dGFu', 'dW5k']
            ]
        ],
        [
            [
                ['ZGZt'],
                ['ZXhw', 'c2lu', 'bW9k', 'ZGZt', 'bW9k', 'c2lu', 'bGJo', 'bGJo', 'Y29z', 'Y29z', 'ZGZt', 'Y29z']
            ],
            [
                ['Y29z', 'Y29z'],
                ['bGJo', 'bW9k', 'ZGZt', 'YWJz', 'YWJz', 'Y29z', 'cmFk', 'bGJo', 'YWJz', 'bGJo', 'YWJz', 'dGFu']
            ],
            [
                ['dW5k'],
                ['dGFu', 'ZGZt', 'bW9k', 'dW5k', 'dGFu', 'cmFk', 'dGFu', 'cmFk', 'bW9k', 'dW5k', 'Y29z', 'dW5k']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'YWJz', 'bW9k', 'cmFk', 'bW9k', 'cmFk', 'ZGZt', 'bGJo']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'Y29z', 'Y29z', 'bGJo', 'bW9k', 'cmFk', 'dW5k', 'bW9k']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'ZGZt', 'ZXhw', 'ZXhw', 'YWJz', 'YWJz', 'cmFk']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'Y29z', 'c2lu', 'Y29z', 'c2lu']
            ]
        ],
        [
            [
                ['ZGZt', 'ZXhw'],
                ['ZXhw', 'ZGZt', 'YWJz', 'ZGZt', 'cmFk', 'ZGZt', 'cmFk', 'ZGZt', 'ZGZt', 'ZGZt', 'ZXhw', 'ZXhw']
            ],
            [
                ['Y29z', 'Y29z', 'ZXhw'],
                ['bGJo', 'ZGZt', 'Y29z', 'ZXhw', 'bW9k', 'dGFu', 'ZGZt', 'ZGZt', 'dW5k', 'dGFu', 'ZGZt', 'c2lu']
            ],
            [
                ['dW5k', 'c2lu'],
                ['ZXhw', 'c2lu', 'YWJz', 'dGFu', 'ZXhw', 'bW9k', 'bGJo', 'dGFu', 'bW9k', 'dW5k', 'dGFu', 'dW5k']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'Y29z', 'c2lu', 'dW5k', 'YWJz', 'cmFk', 'bGJo', 'ZGZt', 'bGJo']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'YWJz', 'bGJo', 'Y29z', 'bGJo', 'ZXhw', 'Y29z', 'Y29z', 'dGFu']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'dGFu', 'bGJo', 'bGJo', 'c2lu', 'Y29z', 'bW9k', 'ZXhw']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'YWJz', 'c2lu', 'cmFk', 'Y29z', 'bW9k', 'ZGZt', 'dW5k', 'bGJo']
            ]
        ],

        [
            [
                ['ZGZt', 'ZXhw'],
                ['Y29z', 'c2lu', 'bW9k', 'dW5k', 'ZXhw', 'YWJz', 'ZXhw', 'dGFu', 'bW9k', 'ZXhw', 'dW5k', 'Y29z']
            ],
            [
                ['Y29z', 'Y29z', 'ZXhw'],
                ['dW5k', 'bW9k', 'dW5k', 'bGJo', 'bW9k', 'bGJo', 'c2lu', 'cmFk', 'cmFk', 'cmFk', 'c2lu', 'dGFu']
            ],
            [
                ['dW5k', 'c2lu'],
                ['Y29z', 'bW9k', 'cmFk', 'ZGZt', 'dGFu', 'bW9k', 'c2lu', 'Y29z', 'YWJz', 'YWJz', 'Y29z', 'ZGZt']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'Y29z', 'c2lu', 'dW5k', 'ZXhw', 'ZXhw', 'cmFk', 'Y29z', 'cmFk']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'YWJz', 'bGJo', 'Y29z', 'ZGZt', 'bW9k', 'cmFk', 'YWJz', 'cmFk']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'dGFu', 'bGJo', 'c2lu', 'YWJz', 'dW5k', 'c2lu', 'bW9k']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'YWJz', 'c2lu', 'dGFu', 'dW5k', 'bW9k', 'bGJo', 'bW9k', 'Y29z']
            ]
        ],
        [
            [
                ['cmFk', 'cmFk'],
                ['c2lu', 'cmFk', 'ZGZt', 'ZXhw', 'bW9k', 'YWJz', 'c2lu', 'dW5k', 'dGFu', 'YWJz', 'cmFk', 'dGFu']
            ],
            [
                ['Y29z', 'YWJz', 'bW9k'],
                ['bGJo', 'YWJz', 'dW5k', 'bGJo', 'cmFk', 'cmFk', 'dW5k', 'YWJz', 'ZXhw', 'ZGZt', 'Y29z', 'Y29z']
            ],
            [
                ['dW5k', 'dW5k'],
                ['ZGZt', 'ZGZt', 'dW5k', 'cmFk', 'ZGZt', 'c2lu', 'cmFk', 'YWJz', 'dW5k', 'bGJo', 'ZGZt', 'ZXhw']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'dW5k', 'YWJz', 'cmFk', 'Y29z', 'ZXhw', 'dGFu', 'dGFu']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'ZXhw', 'c2lu', 'ZXhw', 'dW5k', 'dW5k', 'dW5k', 'bW9k', 'dW5k']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'bW9k', 'ZGZt', 'YWJz', 'ZXhw', 'dGFu', 'c2lu', 'ZXhw']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'YWJz', 'c2lu', 'cmFk', 'Y29z', 'cmFk', 'dW5k', 'ZGZt', 'dGFu']
            ]
        ],
        [
            [
                ['ZXhw', 'dGFu'],
                ['c2lu', 'ZGZt', 'ZXhw', 'bW9k', 'ZXhw', 'c2lu', 'YWJz', 'cmFk', 'cmFk', 'Y29z', 'bW9k', 'ZXhw']
            ],
            [
                ['Y29z', 'ZGZt', 'ZGZt'],
                ['YWJz', 'cmFk', 'c2lu', 'Y29z', 'YWJz', 'ZGZt', 'YWJz', 'dW5k', 'dW5k', 'Y29z', 'dW5k', 'Y29z']
            ],
            [
                ['Y29z', 'YWJz', 'dGFu'],
                ['ZGZt', 'bW9k', 'YWJz', 'ZGZt', 'c2lu', 'YWJz', 'dW5k', 'dW5k', 'YWJz', 'ZXhw', 'bW9k', 'Y29z']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'YWJz', 'dW5k', 'dGFu', 'YWJz', 'YWJz', 'ZGZt', 'dW5k']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'ZXhw', 'bGJo', 'bGJo', 'YWJz', 'dGFu', 'dW5k']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'Y29z', 'bW9k', 'cmFk', 'Y29z', 'ZXhw', 'dW5k', 'ZXhw', 'cmFk']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'Y29z', 'YWJz']
            ]
        ],
        [
            [
                ['Y29z', 'Y29z', 'dGFu'],
                ['bW9k', 'cmFk', 'bGJo', 'dGFu', 'dW5k', 'Y29z', 'bGJo', 'ZGZt', 'bGJo', 'bW9k', 'ZGZt', 'c2lu']
            ],
            [
                ['bW9k', 'bGJo'],
                ['dW5k', 'ZGZt', 'ZXhw', 'YWJz', 'c2lu', 'ZXhw', 'ZGZt', 'bW9k', 'ZXhw', 'dW5k', 'ZGZt', 'bW9k']
            ],
            [
                ['ZXhw', 'ZXhw'],
                ['ZXhw', 'Y29z', 'dW5k', 'ZXhw', 'dGFu', 'YWJz', 'dW5k', 'ZXhw', 'dGFu', 'dGFu', 'dW5k', 'c2lu']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'bGJo', 'dW5k', 'bW9k', 'ZGZt', 'ZGZt', 'YWJz']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'dGFu', 'YWJz', 'Y29z', 'ZXhw', 'ZGZt', 'YWJz', 'ZXhw']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'ZXhw', 'dW5k', 'dGFu', 'dGFu', 'dW5k', 'bW9k', 'ZGZt']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'Y29z', 'ZXhw', 'YWJz', 'dGFu', 'YWJz', 'bGJo', 'bW9k']
            ]
        ],
        [
            [
                ['ZGZt'],
                ['c2lu', 'ZXhw', 'dW5k', 'dW5k', 'dGFu', 'dW5k', 'ZXhw', 'c2lu', 'ZXhw', 'bW9k', 'ZGZt', 'ZXhw']
            ],
            [
                ['Y29z', 'YWJz'],
                ['c2lu', 'cmFk', 'bGJo', 'cmFk', 'YWJz', 'bGJo', 'ZGZt', 'dGFu', 'ZGZt', 'dW5k', 'ZXhw', 'dW5k']
            ],
            [
                ['dW5k'],
                ['cmFk', 'YWJz', 'Y29z', 'bW9k', 'bGJo', 'bGJo', 'c2lu', 'c2lu', 'ZGZt', 'dW5k', 'bGJo', 'c2lu']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'YWJz', 'bW9k', 'ZGZt', 'YWJz', 'ZXhw', 'YWJz', 'ZXhw']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'Y29z', 'YWJz', 'Y29z', 'ZXhw', 'Y29z', 'dW5k', 'YWJz']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'dW5k', 'YWJz', 'c2lu', 'bW9k', 'dW5k', 'YWJz']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'Y29z', 'ZXhw', 'c2lu', 'dW5k', 'dGFu', 'dW5k']
            ]
        ],
        [
            [
                ['ZGZt'],
                ['ZXhw', 'c2lu', 'bW9k', 'ZGZt', 'cmFk', 'bW9k', 'ZGZt', 'cmFk', 'bGJo', 'dGFu', 'ZGZt', 'ZXhw']
            ],
            [
                ['Y29z', 'Y29z'],
                ['bGJo', 'bW9k', 'ZGZt', 'YWJz', 'dGFu', 'bW9k', 'bGJo', 'YWJz', 'bGJo', 'dGFu', 'YWJz', 'bGJo']
            ],
            [
                ['dW5k'],
                ['dGFu', 'ZGZt', 'bW9k', 'dW5k', 'bGJo', 'c2lu', 'bW9k', 'ZGZt', 'dW5k', 'dW5k', 'ZXhw', 'bGJo']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'YWJz', 'bW9k', 'cmFk', 'bW9k', 'cmFk', 'dW5k', 'dGFu']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'Y29z', 'Y29z', 'bGJo', 'bW9k', 'cmFk', 'bGJo', 'Y29z']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'ZGZt', 'ZXhw', 'ZXhw', 'YWJz', 'ZXhw', 'c2lu']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'Y29z', 'c2lu', 'Y29z', 'c2lu']
            ]
        ],
        [
            [
                ['ZGZt', 'ZXhw'],
                ['ZXhw', 'cmFk', 'bW9k', 'ZGZt', 'dW5k', 'dGFu', 'dW5k', 'cmFk', 'dW5k', 'dGFu', 'dGFu', 'dW5k']
            ],
            [
                ['Y29z', 'Y29z', 'ZXhw'],
                ['bGJo', 'ZGZt', 'Y29z', 'ZXhw', 'cmFk', 'cmFk', 'c2lu', 'ZXhw', 'Y29z', 'c2lu', 'dW5k', 'ZXhw']
            ],
            [
                ['dW5k', 'c2lu'],
                ['ZXhw', 'c2lu', 'YWJz', 'bGJo', 'YWJz', 'c2lu', 'bW9k', 'dW5k', 'bGJo', 'ZXhw', 'c2lu', 'ZGZt']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'Y29z', 'c2lu', 'dW5k', 'YWJz', 'cmFk', 'YWJz', 'Y29z', 'ZGZt']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'YWJz', 'bGJo', 'Y29z', 'bGJo', 'dGFu', 'c2lu', 'bW9k', 'cmFk']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'dGFu', 'bGJo', 'bGJo', 'c2lu', 'YWJz', 'YWJz', 'ZXhw']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'YWJz', 'c2lu', 'cmFk', 'Y29z', 'bW9k', 'ZGZt', 'YWJz', 'bW9k']
            ]
        ],
        [
            [
                ['ZGZt', 'ZXhw'],
                ['c2lu', 'bGJo', 'dW5k', 'dW5k', 'cmFk', 'dGFu', 'Y29z', 'bGJo', 'bGJo', 'ZXhw', 'dGFu', 'Y29z']
            ],
            [
                ['Y29z', 'Y29z', 'ZXhw'],
                ['dW5k', 'bW9k', 'dW5k', 'bGJo', 'bGJo', 'dGFu', 'c2lu', 'c2lu', 'ZGZt', 'c2lu', 'dGFu', 'cmFk']
            ],
            [
                ['dW5k', 'c2lu'],
                ['Y29z', 'bW9k', 'ZGZt', 'Y29z', 'bGJo', 'bGJo', 'cmFk', 'cmFk', 'dW5k', 'Y29z', 'ZXhw', 'dGFu']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'Y29z', 'c2lu', 'dW5k', 'ZXhw', 'YWJz', 'dW5k', 'bW9k', 'ZGZt']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'YWJz', 'bGJo', 'Y29z', 'ZGZt', 'cmFk', 'bW9k', 'cmFk', 'bW9k']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'c2lu', 'dGFu', 'bGJo', 'c2lu', 'YWJz', 'dW5k', 'ZGZt', 'Y29z']
            ],
            [
                ['c2lu'],
                ['c2lu', 'c2lu', 'c2lu', 'c2lu', 'YWJz', 'c2lu', 'dGFu', 'dW5k', 'bW9k', 'dW5k', 'dW5k', 'cmFk']
            ]
        ]
    ]
    def t(self, arraydigital):
        digital = u''
        for i in range(len(arraydigital[0])):
            digital += str(self.a[base64.b64decode(arraydigital[0][i]).decode('utf-8')])
        digital += "."
        for j in range(len(arraydigital[1])):
            digital += str(self.a[base64.b64decode(arraydigital[1][j]).decode('utf-8')])
        return float(digital) 