// Note: this is an automatically generated file. Do not edit.

/**
 * Generated from library/atoms/notification.idd by tools/grace/lower_types.py
 */

/**
 * The status (Term status): pending | delivered | failed | expired
 */
export type NotificationState = { readonly tag: "pending" } | { readonly tag: "delivered" } | { readonly tag: "failed" } | { readonly tag: "expired" };


/**
 * One notification (Term records: notification — one delivery record, carrying notification id, recipient reference, payload, creation instant, status and, once it ends, one terminal stamp.)
 */
export interface Notification {
  readonly notificationId: string;
  readonly recipientRef: string;
  readonly payload: string;
  /**
   * instant
   */
  readonly createdAt: string;
  readonly status: NotificationState;
  readonly deliveredAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly failedAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
  readonly expiredAt: { readonly tag: "given"; readonly value: string } | { readonly tag: "none" };
}

