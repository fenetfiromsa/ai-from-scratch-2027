
class DataBatch:
    

    def __init__(self, data):
        self.data = data

    def __len__(self):
        return len(self.data)  
    def __getitem__(self, key):
        return self.data[key] 
    def __repr__(self):  
        return f"DataBatch(size={len(self.data)})"     
    def normalize(self):
        min_val = min(self.data)
        max_val = max(self.data)
        return [(x-min_val)/ (max_val -min_val) for x in self.data]

batch = DataBatch([12.5, 45.0, 23.1, 88.4])
print(batch)  
print(len(batch))
print(batch[1:3])   
batch.normalize() 


class BaseModel:
    def __init__(self, name):
        self.name = name
        self.is_trained = False
    def train(self, data):
        raise NotImplementedError("Subclasses must implement train()")
    def predict(self, x):
        raise NotImplementedError("Subclasses must implement predict()")
class ThresholdClassifier(BaseModel):
    def train(self, data):
        avg = sum(data)/len(data)
        self.threshold = avg
        self.is_trained = True
    def predict(self, x):
        if self.is_trained == False:
            raise RuntimeError("Model must be trained before calling predict")
        elif x >= self.threshold:
            return 1
        else: 
            return 0
    def __call__(self, x):
        return self.predict(x)
model = ThresholdClassifier("passfailmodel")
model.train(batch)
assert model(50) == 1
assert model(20) == 0

    

      



        

