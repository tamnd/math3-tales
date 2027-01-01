---
title: Hàng rào trăm khúc quanh
form: 2
quote: "Tôi đứng ở một phía suốt cả đời. Chưa ai nói cho tôi biết đó là phía nào."
by: "Cây cọc thứ ba tính từ góc rào"
---

Mùa xuân nào ông hàng xóm cũng gửi sang một tờ hóa đơn về con dê. Con dê được buộc vào một cái cột sau nhà kho. Cỏ ở trong hàng rào cũ là của nông trại, còn cỏ ở ngoài là của ông hàng xóm, nên nếu con dê đứng ở ngoài thì hóa đơn ấy đúng. Khổ nỗi là cái hàng rào. Cụ cố của bác trồng cỏ dựng hàng rào vào một năm mưa nhiều, không có dây mà cũng chẳng có kiên nhẫn, hễ gặp vũng nước là cụ đi vòng. Các vũng nước đã khô từ lâu. Hàng rào thì vẫn còn đủ một trăm góc.

"Trong hay ngoài?" bác trồng cỏ hỏi. Con dê đang ăn, và xem ra ở phía nào cũng hài lòng như nhau.

![Hình 1. Hàng rào của cụ cố nhìn từ trên xuống, có một trăm góc, có con dê và một người bù nhìn.](figs/01-vi.svg)

## Đếm trên đường đi ra

Cậu Oliver thấy chuyện này dễ. Con dê nhìn về phía nào cũng có hàng rào, vậy là ở trong. Cô bé Alice chỉ sang người bù nhìn ở bên kia khúc quanh. Bù nhìn nhìn về phía nào cũng thấy hàng rào. Nếu đó là lý do thì cả hai đều ở trong. Nhưng giữa hai chỗ ấy chỉ có đúng một lớp rào, nên phải có một bên sai.

Muốn biết bên nào thì không cần lần theo hàng rào. Từ chỗ con dê, ta cứ đi thẳng ra đến tận đồng trống, và đếm xem phải trèo qua rào mấy lần. Mỗi lần trèo qua là một lần đổi phía. Đến cuối thì chắc chắn ta ở ngoài. Bây giờ nghĩ ngược lại: trước lần trèo cuối cùng ta ở trong, trước lần áp chót ta ở ngoài, cứ thế lùi dần. Trèo một số lẻ lần thì lúc đầu ở trong, trèo một số chẵn lần thì lúc đầu ở ngoài.

| Đi thẳng ra ngoài | Bắc | Đông | Nam | Tây |
|---|---:|---:|---:|---:|
| Từ chỗ con dê | 3 | 5 | 1 | 3 |
| Từ chỗ bù nhìn | 2 | 6 | 2 | 2 |

![Hình 2. Từ mỗi chỗ có bốn đường thẳng đi ra. Từ chỗ con dê, số lần cắt rào luôn lẻ, từ chỗ bù nhìn thì luôn chẵn.](figs/02-vi.svg)

Con dê ở trong. Đi đường khác thì số lần có thể khác, nhưng lẻ vẫn là lẻ, chẵn vẫn là chẵn. Còn nếu đường đi chỉ chạm vào một góc, mà hàng rào vẫn nằm nguyên ở một phía, thì không tính là trèo qua.

## Chỉ có một phía trong

Cách đếm ấy dựa vào một điều mà ở sân chưa ai nói ra: hàng rào có đúng hai phía, một phía trong và một phía ngoài. Hàng rào khép kín, nghĩa là quay về đúng cây cọc đầu tiên. Và không chỗ nào hàng rào tự cắt mình. Một đường cong kín như thế gọi là **đường cong đơn đóng**. Hình số tám cũng khép kín, nhưng tự cắt ở giữa. Đi dọc theo số tám thì một vòng nằm bên tay trái, vòng kia nằm bên tay phải. Khi ấy câu "ruộng ở bên tay trái" không còn nghĩa cho cả hình.

![Hình 3. Bên trái là một đường cong kín không tự cắt. Bên phải là hình số tám: một vòng nằm bên tay trái người đi, vòng kia nằm bên tay phải.](figs/03-vi.svg)

Mỗi đường cong đơn đóng trong mặt phẳng có đúng một phía trong và một phía ngoài. Đó là **định lý Jordan**. Với hàng rào gồm những đoạn thẳng, cách đếm ở trên đã gần thành một chứng minh. Nhưng một đường cong còn có thể uốn lượn trong từng khúc uốn, cứ thế mãi, không có lấy một đoạn thẳng, và khi ấy chứng minh vừa dài vừa khó. Ở đây ta tạm tin định lý này mà không chứng minh.

Vậy định lý Green có đúng cho thửa ruộng như thế không? Riêng với hàng rào này thì ta đã có đủ mọi thứ. Ta cắt từ góc này sang góc kia, lúc nào cũng cắt qua phía trong, cho đến khi chỉ còn toàn tam giác. Thửa ruộng có một trăm góc cho $98$ tam giác, vì mỗi nhát cắt lấy đi một tam giác và một góc, còn ba góc cuối cùng cũng làm thành một tam giác. Dải lên bắc nào đi qua tam giác cũng liền một mảnh, dải sang đông cũng vậy. Thế nên định lý đúng cho từng tam giác, theo Chương 13.2, và ở các hàng giậu chung thì đường đi triệt tiêu, như ở Chương 13.3.

![Hình 4. Thửa ruộng trong hàng rào, cắt thành 98 tam giác.](figs/04-vi.svg)

Hàng rào cong ở khắp nơi thì không phải lúc nào cũng cắt được như thế. Ta đặt một lưới ô vuông nhỏ lên thửa ruộng. Định lý đúng cho các ô nguyên vẹn, phần còn lại là một dải mẩu vụn mỏng dọc theo rào. Ô vuông càng nhỏ thì phần góp của mẩu vụn càng ít, ít đến mức nào cũng được, nhưng chứng minh điều này thì dài hơn, và ta cũng tạm tin như vậy. Tóm lại, định lý Green đúng ở phía trong mọi hàng rào đơn đóng ghép từ hữu hạn đoạn trơn.

::: {.verse}
**Hàng rào của cụ cố**

| Gặp vũng nước, cụ vòng,
| Đóng một cây cọc gỗ.
| Gặp vũng nữa, cụ vòng,
| Lại đóng thêm vài chỗ.
|
| Vũng nước nay đã khô,
| Hàng rào còn đứng đó.
| Hỏi dê: trong hay ngoài?
| Dê nhìn, rồi nhai cỏ.
:::

## Gió quanh cột

Giờ đến cái cột. Ở Chương 12 ta đã gặp một ngọn gió thổi thành vòng tròn quanh cột, càng ra xa càng yếu. Ở cách cột một khoảng $r$, gió mạnh $1/r$. Nếu cột ở $(0;\ 0)$ thì gió ấy là

$$\Bigl(\frac{-y}{x^2+y^2};\ \frac{x}{x^2+y^2}\Bigr).$$

Oliver chẳng muốn đẩy bánh xe dọc theo một trăm cạnh. Cậu thử gió trước. Tại $(2;\ 1)$, phần gió lên bắc có độ dốc theo hướng đông là $-\frac3{25}$, phần gió sang đông có độ dốc theo hướng bắc cũng là $-\frac3{25}$. Vậy rot bằng $0$. Cậu thử thêm vài chỗ, chỗ nào cũng $0$. Nói chung, cả hai độ dốc đều bằng $\dfrac{y^2-x^2}{(x^2+y^2)^2}$. Vậy thì tổng ở bên trong là $0$, Oliver kết luận, và bánh xe cứ việc nằm trong kho.

Alice đi quanh cột theo ba đường tròn rồi ghi lại:

| Cách cột | Độ mạnh | Độ dài đường tròn | Cả vòng |
|---:|---:|---:|---:|
| $2$ | $\frac12$ | $4\pi$ | $2\pi$ |
| $1$ | $1$ | $2\pi$ | $2\pi$ |
| $\frac1{10}$ | $10$ | $\frac15\pi$ | $2\pi$ |

![Hình 5. Gió quanh cột. Ở khoảng cách 2, gió chỉ mạnh bằng một nửa so với ở khoảng cách 1.](figs/05-vi.svg)

Không lần nào được $0$, mà lần nào cũng ra cùng một số. Định lý sai chăng? Không, chỉ là Oliver dùng định lý ở chỗ không dùng được. Định lý cần một ngọn gió có độ dốc không nhảy ở *toàn bộ* phía trong. Ngay tại cột thì ngọn gió này không tồn tại, vì ở đó $1/r$ là phép chia cho $0$. Oliver đã thử mọi chỗ, trừ đúng một chỗ, và cả con số $2\pi$ đến từ chỗ ấy.

Chương 13.3 đã chỉ cách làm. Ta coi cái cột như một cái ao. Vẽ một đường tròn nhỏ quanh cột, nhỏ đến mức nằm gọn trong hàng rào. Giữa hàng rào và đường tròn, gió tốt ở mọi nơi và rot bằng $0$. Vậy hai vòng bằng nhau, nếu cả hai đều đi ngược chiều kim đồng hồ, mà vòng nhỏ là $2\pi$. Một trăm cái góc không hề ảnh hưởng đến kết quả.

![Hình 6. Cái cột được khoét ra bằng một đường tròn nhỏ. Ở phần ruộng giữa hai đường đi, rot bằng 0, nên hai vòng lớn bằng nhau.](figs/06-vi.svg)

Còn nếu cột đứng ngoài hàng rào? Khi ấy gió tốt ở toàn bộ phía trong, phép thử của Oliver là đủ, và cả vòng bằng $0$. Vậy bánh xe chỉ có thể cho một trong hai số, $2\pi$ hoặc $0$, và số ấy cho biết cột ở trong hay ở ngoài. Bánh xe chẳng đếm lần trèo nào, cũng chẳng nhìn vào đám cỏ.

## Sợi dây cũng nói như thế

Số $2\pi$ ấy từ đâu ra thì có thể thấy tận mắt. Buộc một sợi dây vào cột, đưa đầu kia cho người đi cầm. Gió thổi vuông góc với dây, mạnh $1/r$. Một bước sang ngang làm dây quay một góc nhỏ thì dài bằng $r$ nhân góc ấy, và cứ mỗi đơn vị độ dài, gió cho $1/r$. Nhân lại thì được đúng góc quay. Còn bước thẳng ra xa cột thì không được gì. Vậy tổng dọc đường đi chính là góc mà sợi dây đã quay.

Alice cầm dây đi hết hàng rào. Đến góc thứ năm mươi, dây đã quay khoảng một vòng rưỡi quanh cái cột của con dê. Rồi hàng rào đưa cô quay lại ở mặt bên kia, và dây cũng quay ngược về. Đến góc cuối cùng, dây dừng ở đúng một vòng, $2\pi$. Sau đó cô buộc dây vào người bù nhìn. Dây đưa qua đưa lại, và rốt cuộc quay được $0$ vòng.

![Hình 7. Số vòng quay của dây dọc theo một trăm góc. Quanh con dê còn lại một vòng, quanh bù nhìn không còn vòng nào.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ con dê không chịu nói đến một vòng đi biết trả lời.](figs/08-vi.svg)

Tờ hóa đơn được gửi trả ông hàng xóm, kèm một hình vẽ. Nhưng bác trồng cỏ không viết thêm lời chào nào. Con dê đã ở trong thì bù nhìn phải ở ngoài, tức là suốt sáu mươi năm nay bù nhìn của bác canh lúa mạch cho ông hàng xóm, mà chưa ai trả công.

::: {.verse}
**Sợi dây ở cột**

| Sợi dây quay một vòng trời,
| Quay thêm nửa nữa rồi thôi, quay về.
| Đến nơi cọc cũ, ngồi nghe:
| Một vòng, dây nói, chẳng hề dối ai.
| Dê trong rào, chớ cãi hoài,
| Hóa đơn xin trả ra ngoài cổng kia.
:::

Vậy là đi một vòng thì biết ai đang ở trong ruộng. Nhưng thư trả lời của ông hàng xóm đến ngay chuyến sau: ông đòi tiền thuê thửa ruộng nằm cạnh đám lúa mạch, mà tiền thuê thì tính theo diện tích. Liệu có thể đi quanh một thửa ruộng rồi về nhà với diện tích của nó, mà không đặt bàn chân nào lên cỏ?

## Bí mật toán học

> **Định lý Jordan (tạm tin):** một đường cong đơn đóng trong mặt phẳng chia phần còn lại của mặt phẳng thành đúng hai phần: phía trong, bị chặn, và phía ngoài, không bị chặn.
>
> **Lẻ và chẵn:** cho một hàng rào kín gồm các đoạn thẳng, không tự cắt. Đường thẳng đi từ một điểm ra thật xa cắt hàng rào một số lẻ lần nếu điểm ấy ở trong, một số chẵn lần nếu điểm ấy ở ngoài.
>
> **Định lý Green:** cho $D$ là phía trong của một đường cong đơn đóng trơn từng khúc $C_0$, bỏ đi phía trong của các đường cong cùng loại $C_1,\dots,C_k$ nằm rời nhau trong đó. Nếu $P$ và $Q$ có các đạo hàm riêng liên tục trên một tập mở chứa $D$ và biên của $D$, thì $\oint_{\partial D}P\,dx+Q\,dy=\iint_D\Bigl(\dfrac{\partial Q}{\partial x}-\dfrac{\partial P}{\partial y}\Bigr)\,dA$, trong đó $C_0$ đi ngược chiều kim đồng hồ, còn $C_1,\dots,C_k$ đi theo chiều kim đồng hồ.
>
> **Gió quanh cột:** dọc theo một đường cong đơn đóng đi ngược chiều kim đồng hồ và không qua cột, cả vòng bằng $2\pi$ nếu cột ở trong, bằng $0$ nếu cột ở ngoài.

Ở đây định lý Green được chứng minh cho những miền cắt được thành hữu hạn miền cơ bản, còn với các miền khác thì ta tạm tin. Dòng cuối suy ra từ định lý, nhờ đường tròn nhỏ quanh cột. Ngọn gió này có rot bằng $0$ ở mọi nơi có gió. Nhưng vùng có gió bị thủng một lỗ ở chỗ cột, nên đây không phải gió của một quả đồi.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đường cong đơn đóng | Một hàng rào, chứ không phải số tám | Để nói được trong và ngoài |
| Lẻ hay chẵn | Trèo qua rào trên đường đi ra | Chỉ cần một đường thẳng là biết |
| Cắt thành tam giác | 100 góc cho 98 tam giác | Đưa định lý đến mọi thửa ruộng có cạnh thẳng |
| Điểm bị thiếu | Phép thử đúng ở mọi nơi, trừ chỗ cột | Xem xét toàn bộ phía trong trước khi dùng định lý |
| $2\pi$ hoặc $0$ | Sợi dây quay | Biết cột ở trong hay ở ngoài |

## Thử nghĩ xem

1. Từ một chỗ gần hàng rào kín, một đường thẳng đi ra ngoài cắt rào $7$ lần. Cũng từ chỗ ấy, có đường thẳng nào đi ra mà chỉ cắt rào $4$ lần không?
2. Cột ở $(0;\ 0)$. Đi quanh hình vuông từ $x=1$ đến $3$ và từ $y=-1$ đến $1$ thì gió quanh cột cho bao nhiêu? Đi quanh hình vuông từ $x=-1$ đến $1$ và từ $y=-1$ đến $1$ thì sao? Còn đi theo elip $\dfrac{x^2}9+y^2=1$, theo chiều kim đồng hồ?
3. Một ngọn gió có rot bằng $0$ ở mọi nơi, trừ tại một cái cột, nơi gió không xác định. Đi ngược chiều kim đồng hồ theo một đường tròn quanh cột thì được $5$. Đi theo hàng rào của cụ cố thì được bao nhiêu, nếu cột đứng ở chỗ con dê? Nếu cột đứng ở chỗ bù nhìn?

::: {.answers}
**Lời giải.** 1. Không. Cắt $7$ lần nghĩa là chỗ ấy ở trong, mà từ trong thì đường nào đi ra cũng cắt một số lẻ lần. 2. Bằng $0$, vì cột ở ngoài. Bằng $2\pi$, vì cột ở trong. Với elip thì bằng $-2\pi$, vì cột ở trong mà ta đi theo chiều kim đồng hồ. 3. Bằng $5$ nếu cột ở chỗ con dê: khoét một đường tròn nhỏ quanh cột thì vòng theo hàng rào, vòng nhỏ và vòng theo đường tròn ban đầu đều bằng nhau. Bằng $0$ nếu cột ở chỗ bù nhìn, vì khi ấy cột ở ngoài.
:::

## Ghi chú lịch sử

**Chẳng thấy lỗi nào.** Camille Jordan công bố chứng minh của mình vào cuối thế kỷ XIX. Năm $1905$, Oswald Veblen viết rằng chứng minh ấy chưa ổn, và suốt một trăm năm nhiều cuốn sách nhắc lại rằng Jordan là người đầu tiên phát biểu định lý, nhưng chưa chứng minh được. Tháng Giêng năm $2005$, Thomas Hales làm xong một chứng minh được máy tính kiểm tra từng dòng. Rồi ông ngồi đọc chính bài viết của Jordan, vì muốn tìm ra lỗi sai nổi tiếng kia. Ông không thấy chỗ nào đáng chê. Ông hỏi những người đã chê, và không ai chỉ ra được một lỗi mà chính mình từng thấy. Chứng minh của Jordan cũng đếm xem một đường thẳng cắt hàng rào gồm những đoạn thẳng bao nhiêu lần, rồi hỏi số ấy lẻ hay chẵn.

*Nguồn: T. C. Hales, "Jordan's Proof of the Jordan Curve Theorem", Studies in Logic, Grammar and Rhetoric 10 (23), 2007.*
