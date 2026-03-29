import pandas as pd

# Read dataset
def read_data():
    df = pd.read_csv("Delivery_Logistics.csv")
    print("Dataset loaded successfully")
    return df


# Preprocess dataset
def preprocess_data(df):
    # Select required columns
    df = df[['delivery_id','distance_km']].copy()
    # Rename columns
    df.columns = ['Location_ID','Distance']
    # Priority assignment
    def assign_priority(distance):
        if distance < 10:
            return "High"
        elif distance < 25:
            return "Medium"
        else:
            return "Low"
    df['Priority'] = df['Distance'].apply(assign_priority)
    return df


# Sort deliveries
def sort_deliveries(df):
    priority_map = {
        'High':1,
        'Medium':2,
        'Low':3
    }
    df['Priority_Value'] = df['Priority'].map(priority_map)
    df = df.sort_values(
        by=['Priority_Value','Distance']
    ).reset_index(drop=True)
    return df


# Assign deliveries to agents (Greedy Load Balancing)
def assign_agents(df):
    agents = {
        'Agent1':{'jobs':[],'total_distance':0},
        'Agent2':{'jobs':[],'total_distance':0},
        'Agent3':{'jobs':[],'total_distance':0}
    }
    for i in range(len(df)):
        row = df.iloc[i]
        # Find least loaded agent
        min_agent = min(
            agents.keys(),
            key=lambda x: agents[x]['total_distance']
        )
        agents[min_agent]['jobs'].append(row.to_dict())
        agents[min_agent]['total_distance'] += row['Distance']
    return agents


# Create output CSV
def create_output(agents):
    rows = []
    for agent in agents:
        for job in agents[agent]['jobs']:
            rows.append([
                agent,
                job['Location_ID'],
                job['Distance'],
                job['Priority']
            ])

    output = pd.DataFrame(
        rows,
        columns=[

            'Agent',
            'Location_ID',
            'Distance',
            'Priority'

        ]
    )
    output.to_csv("output.csv",index=False)
    print("Output file generated")
    return output


# Print summary statistics
def print_summary(agents):
    print("\nDelivery Summary\n")
    totals = []
    for agent in agents:
        dist = agents[agent]['total_distance']
        totals.append(dist)
        print(agent,"Total Distance:",dist)
    avg = sum(totals)/3
    print("\nAverage Distance:",avg)
    print("Distance Difference:",max(totals)-min(totals))

# Main execution
def main():
    df = read_data()
    df = preprocess_data(df)
    df = sort_deliveries(df)
    agents = assign_agents(df)
    output = create_output(agents)
    print_summary(agents)


if __name__ == "__main__":
    main()