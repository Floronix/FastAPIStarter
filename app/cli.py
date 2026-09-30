import typer
from datetime import date
from sqlmodel import select

from app.database import get_cli_session, create_db_and_tables
from app.models import Game, Listing, Rental, Payment, Customer


app = typer.Typer()

@app.command()
def create_customer():
    create_db_and_tables()

    username = typer.prompt("Username")
    email = typer.prompt("Email")
    password = typer.prompt("Password")

    with get_cli_session() as session:
        customer = Customer(
            username=username,
            email=email,
            password=password
        )

        session.add(customer)
        session.commit()

        print(f"Customer created with ID: {customer.id}")
        
        
@app.command()
def seed_games():
    create_db_and_tables()

    with get_cli_session() as session:
        games = [
            Game(title="Minecraft"),
            Game(title="Ghost of Tsushima"),
            Game(title="Elden Ring"),
            Game(title="Dishonored"),
        ]

        session.add_all(games)
        session.commit()

    print("Test games added.")


@app.command()
def view_games():
    create_db_and_tables()

    with get_cli_session() as session:
        games = session.exec(select(Game)).all()

        if not games:
            print("No games in catalogue.")
            return

        print("\nGame Catalogue")
        print("----------------")

        for game in games:
            print(f"{game.game_id}: {game.title}")


@app.command()
def list_game():
    create_db_and_tables()

    customer_id = typer.prompt("Customer ID", type=int)
    game_id = typer.prompt("Game ID", type=int)
    condition = typer.prompt("Game condition")
    price = typer.prompt("Rental price", type=float)

    with get_cli_session() as session:
        customer = session.get(Customer, customer_id)
        game = session.get(Game, game_id)

        if not customer:
            print("Customer not found.")
            return

        if not game:
            print("Game not found.")
            return

        listing = Listing(
            game_id=game_id,
            owner_id=customer_id,
            condition=condition,
            availability="available",
            price=price
        )

        session.add(listing)
        session.commit()

        print("Game listed successfully.")


@app.command()
def rent_game():
    create_db_and_tables()

    listing_id = typer.prompt("Listing ID", type=int)
    renter_id = typer.prompt("Customer ID", type=int)

    with get_cli_session() as session:
        listing = session.get(Listing, listing_id)
        customer = session.get(Customer, renter_id)

        if not listing:
            print("Listing not found.")
            return

        if not customer:
            print("Customer not found.")
            return

        if listing.availability != "available":
            print("Game is not available.")
            return

        rental = Rental(
            listing_id=listing_id,
            renter_id=renter_id,
            rental_date=date.today()
        )

        listing.availability = "rented"

        session.add(rental)
        session.commit()

        print("Game rented successfully.")


@app.command()
def return_game():
    create_db_and_tables()

    rental_id = typer.prompt("Rental ID", type=int)
    amount = typer.prompt("Payment amount", type=float)

    with get_cli_session() as session:
        rental = session.get(Rental, rental_id)

        if not rental:
            print("Rental not found.")
            return

        if rental.return_date:
            print("Game has already been returned.")
            return

        rental.return_date = date.today()

        listing = session.get(Listing, rental.listing_id)

        if listing:
            listing.availability = "available"

        payment = Payment(
            rental_id=rental_id,
            customer_id=rental.renter_id,
            payment_date=date.today(),
            amount=amount
        )

        session.add(payment)
        session.commit()

        print("Game returned and payment recorded.")


if __name__ == "__main__":
    app()