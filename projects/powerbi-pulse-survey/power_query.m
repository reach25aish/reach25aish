// Power Query (M) — load & shape the CSVs. Replace the folder path with your local path or a GitHub raw URL.
// Repeat the pattern for each table; one example fully shown.

let
    Source        = Csv.Document(File.Contents("C:\data\pulse\fact_response.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Promoted      = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Typed         = Table.TransformColumnTypes(Promoted, {{"employee_id", type text}, {"wave_id", type text}, {"question_id", type text}, {"score", Int64.Type}}),
    // Data-quality guard: drop impossible scores and exact duplicates
    ValidScores   = Table.SelectRows(Typed, each [score] <> null and [score] >= 0 and [score] <= 10),
    NoDuplicates  = Table.Distinct(ValidScores, {"employee_id", "wave_id", "question_id"})
in
    NoDuplicates

// dim_wave: convert text to date
// let Source = Csv.Document(File.Contents("C:\data\pulse\dim_wave.csv"), [Delimiter=","]),
//     P = Table.PromoteHeaders(Source),
//     T = Table.TransformColumnTypes(P, {{"wave_id", type text}, {"wave_end_date", type date}})
// in T
