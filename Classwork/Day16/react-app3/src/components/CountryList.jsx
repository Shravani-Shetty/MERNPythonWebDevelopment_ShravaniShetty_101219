export default function CountryList() {
    const countries = ["India", "SriLanka", "Singapur", "Nepal", "Bhutan"]
    return <div>
        <ul>
            {countries.map(item => <li key={item}>{item}</li>)}
        </ul>
    </div>
}