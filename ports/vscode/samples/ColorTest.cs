// Color test file for the Dark Orion theme.
// TODO: compare every token type below against the palette.

using System.Text.RegularExpressions;

namespace DarkOrion.Samples;

/// <summary>Order status values.</summary>
public enum OrderStatus
{
    Pending,
    Shipped,
    Cancelled,
}

public record Order(int Id, string CustomerName, decimal Total, OrderStatus Status);

public interface IOrderRepository
{
    Task<IReadOnlyList<Order>> FindByCustomerAsync(string customerName, CancellationToken cancellationToken);
}

/// <summary>
/// Calculates totals for a list of orders.
/// </summary>
[Serializable]
public sealed class OrderCalculator
{
    private const decimal TaxRate = 0.16m;
    private const int MaxRetries = 3;
    private static readonly Regex EmailPattern = new(@"^[\w.+-]+@[\w-]+\.[\w.]+$", RegexOptions.IgnoreCase);

    private readonly IOrderRepository _repository;
    private readonly List<Order> _orders = new();

    public OrderCalculator(IOrderRepository repository)
    {
        _repository = repository ?? throw new ArgumentNullException(nameof(repository));
    }

    public string Currency { get; init; } = "USD";

    /// <summary>Adds an order after validating it.</summary>
    /// <exception cref="ArgumentException">Thrown when the order is invalid.</exception>
    public void Add(Order order)
    {
        if (order.Total < 0 || order.Status == OrderStatus.Cancelled)
        {
            throw new ArgumentException($"Invalid order #{order.Id}: \"{order.CustomerName}\"");
        }

        _orders.Add(order);
    }

    public decimal TotalWithTax()
    {
        var sum = _orders.Where(o => o.Status != OrderStatus.Cancelled).Sum(o => o.Total);
        return Math.Round(sum * (1 + TaxRate), 2);
    }

    public bool IsValidEmail(string value) => EmailPattern.IsMatch(value) && value.Length <= 254;

    public string Describe(OrderStatus status) => status switch
    {
        OrderStatus.Pending => "Waiting",
        OrderStatus.Shipped => "On the way",
        _ => "Unknown",
    };

    public async Task<IReadOnlyList<Order>?> LoadAsync(string customerName, CancellationToken cancellationToken)
    {
        for (var attempt = 1; attempt <= MaxRetries; attempt++)
        {
            try
            {
                return await _repository.FindByCustomerAsync(customerName, cancellationToken);
            }
            catch (IOException ex) when (attempt < MaxRetries)
            {
                Console.WriteLine($"Retry {attempt}: {ex.Message}");
            }
        }

        return null;
    }
}
