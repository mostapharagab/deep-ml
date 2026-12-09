# --- cell 1 ---
import numpy as np

def train(X, y, W, b):
    """
    Train linear regression weights on standardized data.
    
    Args:
        X: numpy array of shape (n_samples, n_features) -- standardized features
        y: numpy array of shape (n_samples,) -- standardized targets
        W: numpy array of shape (n_features,) -- initial random weights
        b: float -- initial bias (0.0)
    
    Returns:
        W: numpy array of shape (n_features,) -- trained weights
        b: float -- trained bias
    """
    # TODO: implement your training strategy here
    # You can use ANY approach: gradient descent, normal equation,
    # momentum, adaptive learning rates, mini-batching, etc.
    
    def partial_weights(X,y,W,b):
        N,D = X.shape
        y_pred = X @ W + b
        r = y_pred - y
        return (X.T @ r) * 2/N
    def partial_bias(X,y,W,b):
        N,D = X.shape
        y_pred = X @ W + b
        r = y_pred - y
        return np.sum(r)*2/N
        
        
        
        
        
    mse_function_gradient = [
        partial_weights,
        partial_bias
    ]
    def gradient_descent(X, y,W,b, function_deriv,step_size=0.1):
        n_iter = 100
        for _ in range(n_iter):
            
            gradient_w,gradient_b = function_deriv[0](X,y,W,b),function_deriv[1](X,y,W,b)
            W = W - gradient_w*step_size
            b = b - gradient_b*step_size
        return W,b
        
    W,b = gradient_descent(X,y,W,b,mse_function_gradient,0.01)
    return W,b