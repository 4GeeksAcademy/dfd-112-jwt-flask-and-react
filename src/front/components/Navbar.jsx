// import { Link } from "react-router-dom";

// export const Navbar = () => {

// 	return (
// 		<nav className="navbar navbar-light bg-light">

// 			<div className="container">

// 				<Link to="/">
// 					<span className="navbar-brand mb-0 h1">React Boilerplate</span>
// 				</Link>

// 				<div className="ml-auto">
// 					<Link to="/demo">
// 						<button className="btn btn-primary">Check the Context in action</button>
// 					</Link>
// 				</div>

// 			</div>
// 		</nav>
// 	);
// };


import { Link, useNavigate } from "react-router-dom";

export const Navbar = () => {
    const navigate = useNavigate();

    const token = sessionStorage.getItem("token");

    const handleLogout = () => {
        sessionStorage.removeItem("token");
        navigate("/login");
    };

    return (
        <nav className="navbar navbar-expand-lg navbar-light bg-light shadow-sm">

            <div className="container">

                <Link className="navbar-brand" to="/">JWT Auth App</Link>
                
                <div className="ms-auto d-flex gap-2">
                    {!token ? (
                        <>
                            <Link to="/login" className="btn btn-outline-primary">Log In</Link>
                            <Link to="/signup" className="btn btn-primary">Sign Up</Link>
                        </>
                    ) : (
                        <>
                            <Link to="/private" className="btn btn-outline-primary">Home</Link>
                            <Link to="/favorites" className="btn btn-outline-secondary">Favorites</Link>
                            <button onClick={handleLogout} className="btn btn-danger">Log Out</button>
                        </>
                    )}
                </div>
            </div>

        </nav>
    );
};