using Microsoft.AspNetCore.SignalR;

namespace CSharpHub;

public class ExampleHub(ILogger<ExampleHub> Logger) : Hub
{
    public Task CSharpFunction(string parameter)
    {
        Logger.LogInformation("CSharpFunction called with parameter: {Parameter}", parameter);
        return Task.CompletedTask;
    }

    public override async Task OnConnectedAsync()
    {
        Logger.LogInformation("New client connected: {ConnectionId}", Context.ConnectionId);
        await base.OnConnectedAsync();
    }

    public override Task OnDisconnectedAsync(Exception? exception)
    {
        Logger.LogInformation("Client disconnected: {ConnectionId}", Context.ConnectionId);
        return base.OnDisconnectedAsync(exception);
    }
}
