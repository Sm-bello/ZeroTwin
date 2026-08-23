import torch
import torch.nn as nn

class UAVPHMModel(nn.Module):
    def __init__(self, input_dim=4, hidden_dim=64, num_classes=5, num_layers=2):
        """
        CNN-BiLSTM Architecture for UAV Swarm Prognostics and Health Management (PHM)
        
        Inputs:
            input_dim (int): Number of sensor features (vibration, temperature, voltage, acoustic = 4)
            hidden_dim (int): LSTM hidden state dimension
            num_classes (int): Number of health/fault classes (Normal + 4 fault types = 5)
            num_layers (int): Number of stacked LSTM layers
        """
        super(UAVPHMModel, self).__init__()
        
        # 1D Convolutional Layers for local feature extraction
        self.conv1 = nn.Conv1d(in_channels=input_dim, out_channels=32, kernel_size=3, padding=1)
        self.relu = nn.ReLU()
        self.pool = nn.MaxPool1d(kernel_size=2, stride=2)
        
        self.conv2 = nn.Conv1d(in_channels=32, out_channels=64, kernel_size=3, padding=1)
        
        # Bidirectional LSTM for temporal degradation pattern tracking
        # Note: Pooling halves the sequence length, input channels to LSTM now 64
        self.lstm = nn.LSTM(
            input_size=64, 
            hidden_size=hidden_dim, 
            num_layers=num_layers, 
            batch_first=True, 
            bidirectional=True
        )
        
        # Fully connected classifier (Bidirectional doubles hidden dimension)
        self.fc = nn.Linear(hidden_dim * 2, num_classes)
        
    def forward(self, x):
        """
        Forward pass.
        Expected input shape: (batch_size, sequence_length, input_dim)
        PyTorch Conv1d expects: (batch_size, input_dim, sequence_length)
        """
        # Permute for Convolutional layers
        x = x.permute(0, 2, 1)
        
        x = self.conv1(x)
        x = self.relu(x)
        x = self.pool(x)
        
        x = self.conv2(x)
        x = self.relu(x)
        x = self.pool(x)
        
        # Permute back for LSTM: (batch_size, sequence_length, features)
        x = x.permute(0, 2, 1)
        
        lstm_out, (hn, cn) = self.lstm(x)
        
        # Take the final time-step representation from the last LSTM layer
        # Concatenate forward and backward final hidden states
        # hn shape: (num_layers * num_directions, batch_size, hidden_dim)
        forward_hn = hn[-2]
        backward_hn = hn[-1]
        x_encoded = torch.cat((forward_hn, backward_hn), dim=1)
        
        out = self.fc(x_encoded)
        return out

if __name__ == "__main__":
    # Quick sanity check test of model dimensions
    model = UAVPHMModel()
    dummy_input = torch.randn(16, 250, 4) # Batch of 16, 250 time steps, 4 sensors
    output = model(dummy_input)
    print(f"[✓] Model initialized successfully! Output shape: {output.shape}")