import torch

def train(model, train_loader, criterion, optimizer, device):
    model.train()
    train_running_loss = 0.0
    train_correct = 0
    train_total = 0
    for inputs, labels in train_loader:
        inputs, labels = inputs.to(device), labels.to(device)
        optimizer.zero_grad()

        # Forward pass
        logits = model(inputs)
        loss = criterion(logits, labels)
        predictions = logits.argmax(dim=1)

        # Backward pass and optimization
        loss.backward()
        optimizer.step()
        train_correct += (predictions == labels).sum().item()
        train_total += labels.size(0)
        train_running_loss += loss.item() * labels.size(0)

    train_loss = train_running_loss / train_total
    train_accuracy = 100 * train_correct / train_total

    return {
        'train_running_loss': train_running_loss,
        'train_total': train_total,
        'train_correct': train_correct,
        'train_loss': train_loss,
        'train_accuracy': train_accuracy
    }

def eval(model, val_loader, criterion, device):
    model.eval()
    val_correct = 0
    val_total = 0
    val_loss_sum = 0.0
    val_running_loss = 0.0
    all_val_predictions = []
    all_val_labels = []
    with torch.no_grad():
        for inputs, labels in val_loader:
            inputs, labels = inputs.to(device), labels.to(device)
            logits = model(inputs)
            predictions = logits.argmax(dim=1)
            val_correct += (predictions == labels).sum().item()
            val_total += labels.size(0)
            val_loss_sum += criterion(logits, labels).item() * labels.size(0)
            all_val_predictions.extend(predictions.cpu().numpy())
            all_val_labels.extend(labels.cpu().numpy())

    val_loss = val_loss_sum / val_total
    val_accuracy = 100 * val_correct / val_total

    return {
        'val_correct': val_correct,
        'val_total': val_total,
        'val_loss_sum': val_loss_sum,
        'val_running_loss': val_running_loss,
        'all_val_predictions': all_val_predictions,
        'all_val_labels': all_val_labels,
        'val_loss': val_loss,
        'val_accuracy': val_accuracy,
    }