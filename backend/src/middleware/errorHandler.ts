import { Request, Response, NextFunction } from 'express';

/**
 * Middleware global de captura e tratamento de erros (Conceito A).
 * Padroniza respostas JSON de falhas e previne vazamento de stack traces em produção.
 */
export function errorHandler(
  err: any,
  req: Request,
  res: Response,
  next: NextFunction
): void {
  // Log no servidor (ajuda em depuração local)
  console.error('❌ [Global Error Handler]:', err);

  // Status HTTP padrão
  let status = 500;
  let message = err.message || 'Erro interno do servidor';

  // Mapear erros específicos do SQLite/TypeORM
  if (err.code === 'SQLITE_CONSTRAINT' || err.message?.includes('constraint')) {
    status = 400;
    message = 'Erro de integridade dos dados. Verifique se o registro já existe ou possui campos vinculados inválidos.';
  } else if (err.message?.includes('not found') || err.message?.includes('não encontrado')) {
    status = 404;
  } else if (err.status) {
    status = err.status;
  }

  const isProduction = process.env.NODE_ENV === 'production';

  res.status(status).json({
    message,
    status,
    ...(isProduction ? {} : { stack: err.stack })
  });
}
