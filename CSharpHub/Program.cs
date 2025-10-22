using CSharpHub;
using Microsoft.AspNetCore.SignalR;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddSignalR();

var app = builder.Build();

app.MapHub<ExampleHub>("/exampleHub");

app.MapGet("/", async (IHubContext<ExampleHub> exampleHubContext) => 
{
    await exampleHubContext.Clients.All.SendAsync("PythonFunction", "Hello from the C#!");
});

app.Run();
