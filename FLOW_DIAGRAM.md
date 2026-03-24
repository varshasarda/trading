# Live Stream Trading Flow Diagram

## Overall Process Flow

```mermaid
graph TD
    A["Start Application"] --> B["Load API Credentials"]
    B --> C["Initialize WebSocket Stream"]
    C --> D["Initialize Trading Client"]
    D --> E["Subscribe to JPM Minute Bars"]
    E --> F{WebSocket Connected?}
    F -->|Yes| G["Stream Running"]
    F -->|No| H["Wait 10 seconds"]
    H --> E
    G --> I["Receive Bar Data"]
    I --> J["Call handle_bars"]
    J --> K{Process Bar}
    K --> L["Append close price to list"]
    L --> M["Calculate Z-score"]
    M --> N{Z-score less than -2?}
    N -->|Yes| O["Buy Signal"]
    O --> P["Place BUY Order"]
    P --> Q["Print Buy confirmation"]
    N -->|No| R{Z-score greater than 2?}
    R -->|Yes| S["Sell Signal"]
    S --> T["Place SELL Order"]
    T --> U["Print Sell confirmation"]
    R -->|No| V["No Signal"]
    V --> W["Print Z-score"]
    Q --> W
    U --> W
    W --> X{Error?}
    X -->|Yes| Y["Log Error"]
    X -->|No| Z["Continue Streaming"]
    Y --> Z
    Z --> I
```

## Detailed handle_bars Flow

```mermaid
graph TD
    A["Bar Data Received"] --> B["Append bar.close to list"]
    B --> C{Check prices length gte window?}
    C -->|No| D["Return None for Z-score"]
    C -->|Yes| E["Calculate rolling mean"]
    E --> F["Calculate rolling std"]
    F --> G["Calculate Z-score"]
    D --> H{Z-score value?}
    G --> H
    H -->|None| I["Print Z-score = None"]
    I --> J["End - No Signal"]
    H -->|Valid| K{Is Z-score less than -2?}
    K -->|Yes| L["Place BUY Order - 10 shares JPM"]
    K -->|No| M{Is Z-score greater than 2?}
    M -->|Yes| N["Place SELL Order - 10 shares JPM"]
    M -->|No| O["No Signal Generated"]
    L --> P["Print Buy Signal + Z-score"]
    N --> Q["Print Sell Signal + Z-score"]
    O --> R["Print Z-score value"]
    P --> S["End"]
    Q --> S
    R --> S
```

## Z-Score Calculation Flow

```mermaid
graph TD
    A["prices list"] --> B["Get last 15 prices"]
    B --> C["Calculate Mean"]
    C --> D["Calculate Std Dev"]
    D --> E["Get Latest Price"]
    E --> F["Z = (price - mean) / std"]
    F --> G["Return Z-score"]
    G --> H{Check Thresholds}
    H -->|Z less than -2| I["Oversold - BUY"]
    H -->|Z greater than 2| J["Overbought - SELL"]
    H -->|Normal range| K["Normal Range"]
```

## Mean Reversion Strategy Logic

```mermaid
graph TD
    A["Continuous Price Stream"] --> B["Accumulate 15 price points"]
    B --> C["Calculate Mean and Std Dev"]
    C --> D["Calculate Z-score"]
    D --> E{Mean Reversion Signal?}
    E -->|Price too low: Z less -2| F["BUY - Expect revert up"]
    E -->|Price too high: Z gt 2| G["SELL - Expect revert down"]
    E -->|Price normal: -2 to 2| H["WAIT - No action"]
    F --> I["Submit Market Order"]
    G --> I
    H --> J["Monitor next bar"]
    I --> J
    J --> K["Next iteration"]
    K --> D
```

## Error Handling Flow

```mermaid
graph TD
    A["WebSocket Stream Running"] --> B["Exception Occurs"]
    B --> C{Error Type?}
    C -->|WebSocket Error| D["Log WebSocket Error"]
    C -->|Handle Bars Error| E["Log Handle Bars Error"]
    C -->|Order Placement Error| F["Log Order Error"]
    D --> G["Wait 10 seconds"]
    E --> H["Continue Stream"]
    F --> I["Log Failure Details"]
    G --> J["Attempt Reconnection"]
    H --> J
    I --> J
    J --> K["Retry Stream"]
    K --> A
    L["KeyboardInterrupt"] --> M["Graceful Shutdown"]
    M --> N["Stop WebSocket"]
    N --> O["Exit Program"]
```

## Trading Signal Summary

| Condition | Z-Score | Action | Rationale |
|-----------|---------|--------|-----------|
| Oversold | < -2 | BUY 10 shares | Price 2+ std devs below mean, expected to revert up |
| Overbought | > 2 | SELL 10 shares | Price 2+ std devs above mean, expected to revert down |
| Normal | -2 to 2 | HOLD | Price within normal range, no signal |
| Insufficient data | N/A | N/A | Less than 15 data points collected |
