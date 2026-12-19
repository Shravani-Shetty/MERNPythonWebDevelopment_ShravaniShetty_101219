function person(name="",age=0)
{
    this.name= name
    this.age=age
}

const p1 = new person()
console.log(p1)

const p2= new person()
console.log(p2)

const p3=new person("shra",15)
p3.mobile="9630258741"
console.log(p3)

const p4= new person("chipra", 90)
p4.city="pune"
console.log(p4)
