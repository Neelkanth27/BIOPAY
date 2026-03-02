import { useState } from "react";
import ImageCarousel from "./ImageCarousel"; // Adjust path if needed

export function BioPay() {
  const [msg, setmsg] = useState("Welcome to BioPay");

  const viewbal = () => {
    setmsg("Loading...");
    fetch("http://localhost:5000/view-balance")
      .then((res) => res.json())
      .then((res) => setmsg(res.msg))
      .catch((err) => {
        console.error(err);
        setmsg("Error!!");
      });
  };

  const addUser = () => {
    const username = prompt("Enter Username");
    const password = prompt("Enter Password");
    const email = prompt("Enter Email");
    const mobile = prompt("Enter Mobile Number");
    const balance = prompt("Enter Initial Balance");

    setmsg("Registering user...");

    fetch("http://localhost:5000/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        username,
        password,
        email,
        mob: mobile,
        bal: balance,
      }),
    })
      .then((res) => res.json())
      .then((res) => setmsg(res.msg || "User registered successfully"))
      .catch((err) => {
        console.error(err);
        setmsg("Error registering user");
      });
  };

  const addMoney = () => {
    const amt = prompt("Enter Amount");
    setmsg("Loading...");
    fetch(`http://localhost:5000/add-money/${amt}`)
      .then((res) => res.json())
      .then((res) => setmsg(res.msg))
      .catch((err) => {
        console.error(err);
        setmsg("Error!!");
      });
  };

  const assignFP = () => {
    const amt = prompt("Enter User ID");
    setmsg("Loading...");
    fetch(`http://localhost:5000/store-fp/${amt}`)
      .then((res) => res.json())
      .then((res) => setmsg(res.msg))
      .catch((err) => {
        console.error(err);
        setmsg("Error!!");
      });
  };

  const reqMoney = () => {
    const amt = prompt("Enter Amount");
    setmsg("Loading...");
    fetch(`http://localhost:5000/request-money/${amt}`)
      .then((res) => res.json())
      .then((res) => setmsg(res.msg))
      .catch((err) => {
        console.error(err);
        setmsg("Error!!");
      });
  };

  return (
    <main className="min-h-screen flex flex-col md:flex-row bg-gray-950 text-white">
      {/* Left Side */}
      <section className="w-full md:w-1/2 flex items-center justify-center p-8">
        <div className="flex flex-col items-center gap-4 w-full max-w-xs">
          <img
            src="/Project_logo/Project logo.png"
            alt="Project Logo"
            className="w-[100px] h-auto mb-5 rounded-xl shadow-lg"
          />
          <h1 className="text-2xl font-semibold text-center">{msg}</h1>
          <div className="flex flex-col gap-3 w-full mt-6">
            <button onClick={addUser}>Register User</button>
            <button onClick={reqMoney}>Request Money</button>
            <button onClick={addMoney}>Add Money</button>
            <button onClick={viewbal}>View Balance</button>
            <button onClick={assignFP}>Assign Fingerprint to user</button>
          </div>
        </div>
      </section>

      {/* Right Side */}
      <section className="w-full md:w-1/2 flex items-stretch">
        <ImageCarousel />
      </section>
    </main>
  );
}
