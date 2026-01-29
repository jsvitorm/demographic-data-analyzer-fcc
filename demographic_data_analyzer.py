import pandas as pd


def calculate_demographic_data(print_data=True):
    # Read data from file
    df = pd.read_csv('adult.data.csv')

    # How many of each race are represented in this dataset? This should be a Pandas series with race names as the index labels.
    race_count = df['race'].value_counts()

    # What is the average age of men?
    average_age_men = round(df.loc[df['sex'] == 'Male','age'].mean(),1)

    # What is the percentage of people who have a Bachelor's degree?
    df_size = df.shape[0]
    bachelor_size = df.loc[df['education'] == 'Bachelors'].shape[0]
    percentage_bachelors = round((bachelor_size / df_size) * 100,1)

    # What percentage of people with advanced education (`Bachelors`, `Masters`, or `Doctorate`) make more than 50K?
    mask_rich = df['salary'] == '>50K'
    mask_adv_edu = df['education'].isin(['Bachelors','Masters', 'Doctorate'])
    # What percentage of people without advanced education make more than 50K?

    # with and without `Bachelos`, `Masters`, or `Doctorate`
    higher_education_total = df.loc[mask_adv_edu].shape[0]
    lower_education_total = df.loc[~mask_adv_edu].shape[0]

    higher_education = df.loc[mask_rich & mask_adv_edu].shape[0]
    lower_education = df.loc[mask_rich & ~mask_adv_edu].shape[0]

    # percentage with salary >50K
    higher_education_rich = round((higher_education / higher_education_total) * 100,1)
    lower_education_rich = round((lower_education / lower_education_total) * 100,1)

    # What is the minimum number of hours a person works per week (hours-per-week feature)?
    min_work_hours = df['hours-per-week'].min()

    # What percentage of the people who work the minimum number of hours per week have a salary of >50K?
    num_min_workers = df['hours-per-week'] == min_work_hours
    work_min_total = df.loc[num_min_workers].shape[0]
    work_min_rich = df.loc[num_min_workers & mask_rich]

    rich_percentage = round(work_min_rich.shape[0] / work_min_total * 100 ,1)

    # What country has the highest percentage of people that earn >50K?
    df_country = df.groupby(by=['native-country','salary']).size().unstack()
    df_country['pct'] = round(df_country['>50K'] / (df_country['>50K'] + df_country['<=50K']) * 100,1)
    df_country.reset_index(inplace=True)
    country = df_country.loc[df_country['pct'] == df_country['pct'].max()]
    highest_earning_country = country['native-country'].iloc[0]
    highest_earning_country_percentage = country['pct'].iloc[0]

    # Identify the most popular occupation for those who earn >50K in India.
    india_mask = df['native-country'] == 'India'
    df_india = df.loc[india_mask & mask_rich]
    india_rank = df_india['occupation'].value_counts().index[0]
    top_IN_occupation = india_rank

    # DO NOT MODIFY BELOW THIS LINE

    if print_data:
        print("Number of each race:\n", race_count) 
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
        highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
