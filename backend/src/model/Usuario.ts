import { Entity, PrimaryGeneratedColumn, Column, Index } from 'typeorm';

@Entity()
export class Usuario {
  @PrimaryGeneratedColumn()
  id!: number;

  @Index({ unique: true })
  @Column({ unique: true })
  email!: string;

  @Column()
  senha!: string;

  @Column({ default: false })
  isAdmin!: boolean;

  @Column({ default: 'visualizador' })
  role!: string;

  @Column({ default: () => 'CURRENT_TIMESTAMP' })
  dataCriacao!: Date;
}
