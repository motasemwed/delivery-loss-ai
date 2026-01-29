import pandas as pd
import numpy as np
from faker import Faker

fake = Faker()

print("Environment ready ✅")
print("Sample city:", fake.city())
print("Random number:", np.random.randint(1, 100))
