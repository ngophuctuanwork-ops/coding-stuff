package model.room;

import java.util.Objects;

import model.room.enums.RoomType;

public class Room implements IRoom {

	private final String roomNumber;
	private final Double price;
	private final RoomType enumeration;
	
	public Room (final String roomNumber, final Double price, final RoomType enumeration) {
		this.roomNumber = roomNumber;
		this.price = price;
		this.enumeration = enumeration;
	}
	
	@Override
	public String getRoomNumber() {
		return this.roomNumber;
	}

	@Override
	public Double getRoomPrice() {
		return this.price;
	}

	@Override
	public RoomType getRoomType() {
		return this.enumeration;
	}

	@Override
	public boolean isFree() {
		return this.price != null && this.price.equals(0.0);
	}

	@Override
	public String toString() {
		return "Room Number: " + this.roomNumber + " Price: $" + this.price + " Enumeration: " + this.enumeration; 
	}
	
	@Override
	public boolean equals(Object obj) {
		if(obj == this) {
			return true;
		}
		if(!(obj instanceof Room)) {
			return false;
		}
		final Room room = (Room) obj;
		return Objects.equals(this.roomNumber, room.roomNumber);
	}
	@Override
	public int hashCode() {
		return Objects.hash(roomNumber);
	}
}
