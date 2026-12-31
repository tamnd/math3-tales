---
title: Đủ dùng trước giờ tàu chạy
form: 2
quote: "Sáu giờ thì tôi chạy. Có ai bảo tôi là phép tính chưa xong đâu."
by: "Chuyến tàu sáu giờ"
---

Năm giờ rưỡi, bao thư đã nằm trên tàu, tàu đã neo ngoài vũng cảng, còn bác phân thư ca đêm thì đứng trên bến, tay không.

Trong bao có một nghìn lá thư. Chưa ai xem qua lá nào, mà đường ra tàu thì ướt. Lá nào bị hỏng cũng phải được thay phong bì trước khi tới cảng sau. Phong bì mới đóng thành hộp một trăm cái, và một chiếc thuyền chèo đã chờ sẵn để chở hộp ra. Nhưng chở mấy hộp? Sáu giờ tàu chạy.

Trên tàu có đèn, trước cửa phòng phân thư cũng có đèn. Thế là vẫn hỏi được. Thủy thủ sẽ lục bao thư rồi nháy đèn đáp lại một con số. Chỉ vướng một điều, ấy là cuốn sổ tín hiệu của cảng. Trong sổ có tín hiệu cho câu "Bao nhiêu lá mắc tất cả các lỗi sau đây?", nhưng không có tín hiệu nào cho mấy chữ "ít nhất một".

![Hình 1. Tàu đáp được, nhưng chỉ hiểu một kiểu câu hỏi.](figs/01-vi.svg)

Có năm loại lỗi: ướt, rách, dính vết chân mèo, thiếu tem và nhòe mực. Vậy có $5$ câu hỏi về một lỗi, $10$ câu về hai lỗi cùng lúc, $10$ câu về ba lỗi, $5$ câu về bốn lỗi và $1$ câu về cả năm, tổng cộng $31$ câu. Mỗi câu, cả hỏi lẫn đáp, mất một phút. Bắt đầu lúc năm giờ rưỡi mà hỏi đủ $31$ câu thì sáu giờ một phút mới xong.

## Phép tính dừng quá sớm

Quy tắc ở mục 5.2 đếm những lá lành lặn. Lá bị hỏng là tất cả những lá còn lại, nên với chúng các dấu phải đảo ngược. Ta viết $S_1$ cho tổng các câu trả lời về một lỗi, $S_2$ cho tổng các câu trả lời về hai lỗi, và cứ thế. Khi đó số lá bị hỏng là

$$S_1-S_2+S_3-S_4+S_5$$

Nếu phép tính bị cắt giữa chừng, phần đã tính được gọi là **tổng riêng**. Bác phân thư ra đứng bên đèn, Oliver ghi sổ. Đến sáu giờ kém năm, hai người đã hỏi được $25$ câu, và thuyền chèo không thể chờ thêm.

| Lúc | Đã hỏi về | Cộng lại | Tính đến đó |
|---|---|---:|---:|
| 5:35 | một lỗi | $S_1=608$ | 608 |
| 5:45 | hai lỗi | $S_2=307$ | 301 |
| 5:55 | ba lỗi | $S_3=113$ | 414 |

![Hình 2. Ba kết quả trong hai mươi lăm phút. Còn thiếu hai bước.](figs/02-vi.svg)

Oliver cho rằng một phép tính thiếu đoạn cuối thì cũng như cây cầu thiếu đoạn cuối. Bạn nghĩ sao? Ba số $608$, $301$ và $414$ có cho ta biết điều gì không? Và nếu là bạn, bạn gửi mấy hộp?

::: {.verse}
**Hỏi bằng ánh đèn**

| Đèn hỏi: ướt mấy lá?
| Tàu đáp: chớp mấy lần.
| Con hải âu chợt thức,
| Nghiêng đầu, hơi phân vân.
|
| Đèn hỏi: vừa ướt, rách?
| Nước sẫm dần ngoài khơi.
| Chớp, chớp. Thêm con số,
| Và tàu sắp sửa rời.
:::

## Chuyện xảy ra với một lá thư

Suốt hai mươi lăm phút ấy Alice không ngồi yên. Cô làm lại việc đã giúp cô ở mục 5.2: chọn một lá thư và xem lá ấy đã được đếm bao nhiêu lần.

Lấy một lá mắc ba lỗi. Lá này có tên trong ba danh sách một lỗi, nên sau bước đầu đã được đếm $3$ lần. Lá này cũng có tên trong ba danh sách hai lỗi, nên sau bước thứ hai chỉ còn $3-3=0$ lần. Sau bước thứ ba là $3-3+1=1$ lần, và từ đó không đổi nữa. Một lần là vừa đúng, vì đây là một lá bị hỏng.

Cô làm như vậy với từng số lỗi:

| Số lỗi của lá thư | Sau bước 1 | Bước 2 | Bước 3 | Bước 4 và 5 |
|---:|---:|---:|---:|---|
| 1 | 1 | 1 | 1 | 1; 1 |
| 2 | 2 | 1 | 1 | 1; 1 |
| 3 | 3 | 0 | 1 | 1; 1 |
| 4 | 4 | −2 | 2 | 1; 1 |
| 5 | 5 | −5 | 5 | 0; 1 |

Hãy đọc từng cột từ trên xuống. Sau bước 1, không lá nào được đếm dưới một lần. Sau bước 2, không lá nào được đếm quá một lần. Sau bước 3, lại không lá nào dưới một lần. Các lá cùng lệch về một phía, chẳng lá nào che cái sai của lá khác. Nếu mọi lá hỏng đều được đếm ít nhất một lần thì tổng không thể nhỏ hơn số lá hỏng. Nếu mọi lá đều được đếm nhiều nhất một lần thì tổng không thể lớn hơn.

Vậy kết quả thứ nhất quá lớn hoặc vừa đúng, kết quả thứ hai quá nhỏ hoặc vừa đúng, rồi cứ thế luân phiên. Nhưng bảng này chỉ xét năm lỗi. Có phải lúc nào cũng thế không?

## Hàng ngay phía trên

Xét một lá mắc bốn lỗi. Lá này có tên trong $4$, $6$, $4$ và $1$ danh sách. Thêm số $1$ vào đầu, cho danh sách không có tiêu đề, ta được hàng $1$, $4$, $6$, $4$, $1$ của tam giác Pascal. Giờ thì bớt đi rồi trả lại:

$$\begin{aligned}1&=1\\1-4&=-3\\1-4+6&=3\\1-4+6-4&=-1\\1-4+6-4+1&=0\end{aligned}$$

Bỏ dấu đi thì còn $1$, $3$, $3$, $1$, $0$. Đó chính là hàng ngay phía trên trong tam giác.

Không thể khác được, vì tam giác được dựng như thế. Mỗi số là tổng của hai số ở ngay trên: $4=1+3$, $6=3+3$. Vậy $1-4$ là $1-(1+3)$, chỉ còn lại $-3$. Tiếp đến là $6=3+3$. Số $3$ thứ nhất khử mất $-3$, số $3$ thứ hai ở lại. Ở mỗi bước, phần dư cũ bị khử hết, và chỉ còn đúng số tiếp theo của hàng trên, mang dấu của bước ấy.

![Hình 3. Tách mỗi số thành hai số ở ngay trên. Tất cả khử nhau, chỉ còn mảnh cuối.](figs/03-vi.svg)

Số $1$ đứng đầu là một lần mà lá thư hỏng cần được đếm. Do đó một lá mắc $m$ lỗi bị đếm thừa sau các bước $1$, $3$, $5$ và bị đếm thiếu sau các bước $2$, $4$, và sau bước $t$ thì phần thừa hay thiếu là $\binom{m-1}{t}$. Số này bằng $0$ khi $m$ không lớn hơn $t$. Lá thư ít lỗi thì chỉ vài bước là đã được đếm đúng.

Những điều vừa nói về phép tính dở dang có tên là **bất đẳng thức Bonferroni**.

## Đôi ủng trên vạch phấn

Bây giờ ba con số lên tiếng. Nhiều nhất $608$ lá bị hỏng. Ít nhất $301$ lá bị hỏng. Nhiều nhất $414$ lá bị hỏng. Alice kẻ một vạch phấn trên sàn, và bác phân thư đặt một chiếc ủng vào số $301$, chiếc kia vào số $414$. Con số thật phải nằm giữa hai chiếc ủng. Euclid bước tới, ngó chỗ ấy một lát rồi nằm xuống.

![Hình 4. Mỗi hộp là một trăm. Số thật là bao nhiêu thì cũng nằm giữa hai chiếc ủng.](figs/04-vi.svg)

Để biết số hộp thì thế là đủ. Ba hộp thì thiếu, vì cần ít nhất $301$ phong bì. Năm hộp chắc chắn đủ, vì không cần quá $414$ cái. Bốn hộp thì là đánh cuộc. Sáu giờ kém năm, thuyền chèo chở năm hộp rời bến. Đúng sáu giờ, tàu lớn kéo còi rồi đi.

Có điều chẳng ai bảo thủy thủ thôi đếm. Họ lại là những người chu đáo. Từ ngoài khơi ngọn đèn vẫn chớp, mỗi lúc một nhỏ dần, và Oliver chép lại lời đèn: $S_4=27$, rồi lúc sáu giờ một phút, $S_5=3$. Vậy

$$414-27+3=390$$

Có $390$ lá bị hỏng. Bốn hộp cũng đã đủ, nhưng lúc sáu giờ kém năm thì chưa ai biết được điều đó. Trên tàu thừa $110$ phong bì, và đến tận hôm nay thủy thủ tàu ấy vẫn rất chăm viết thư.

![Hình 5. Cả năm kết quả, lần lượt nằm trên rồi nằm dưới số thật.](figs/05-vi.svg)

## Không ai hứa là sẽ gần hơn

Với bao thư này, kết quả sau luôn gần số thật hơn kết quả trước. Quy tắc không hứa điều đó. Quy tắc chỉ hứa về phía: thừa hay thiếu.

Thử hình dung mười lá thư đi qua một trận mưa đá, và lá nào cũng mắc đủ năm lỗi. Khi đó $S_1=50$, $S_2=100$, $S_3=100$, $S_4=50$, $S_5=10$, và các kết quả lần lượt là $50$, $-50$, $50$, $0$, $10$. Kết quả thứ nhất bảo: trong mười lá, nhiều nhất năm mươi lá bị hỏng. Kết quả thứ hai bảo: ít nhất âm năm mươi lá. Cả hai đều đúng, và chẳng dùng được vào việc gì. Phép tính dở dang chỉ đáng giá khi ít có lá nào mắc nhiều lỗi.

![Hình 6. Mười lá thư, mỗi lá năm lỗi. Các kết quả vẫn ở đúng phía, và chỉ được thế thôi.](figs/06-vi.svg)

Mười phong bì ở mục 5.3 thì thuộc loại dễ chịu. Ở đó ta đếm những cách mà không lá thư nào vào đúng phong bì, và tỉ lệ là $1-1+\frac12-\frac16+\cdots$. Dừng sau $\frac12$ thì quá lớn, dừng sau $-\frac16$ thì quá nhỏ. Vậy từ ba lá thư trở lên, tỉ lệ ấy luôn nằm từ $\frac13$ đến $\frac12$, mà chẳng cần biết số $e$ là gì. Thêm hai phần nữa thì từ năm lá trở lên, tỉ lệ nằm từ $0{,}3667$ đến $0{,}3750$.

## Con đường đã đi

![Hình 7. Từ cuốn sổ tín hiệu đến đôi ủng trên vạch phấn.](figs/07-vi.svg)

Bác phân thư lấy tay áo xóa vạch phấn và lẩm nhẩm, như nói với chính mình:

::: {.verse}
**Quá nhiều, quá ít**

| Cộng vào thì quá tay rồi,
| Bớt đi từng cặp, hóa thời thiếu ngay.
| Bộ ba trả lại, lại đầy,
| Thừa hơn một chút, tàu nay rời bờ.
| Tìm đâu đáp số bây giờ?
| Giữa hai kết quả còn chờ trên trang.
:::

Rồi bác pha trà, bày giấy bút lên chiếc bàn dài và mời mọi người tự tay làm thử. Vẫn còn một câu hỏi bỏ ngỏ từ cái đêm tắt đèn. Số của mười lá thư suy ra được từ số của chín lá, chỉ bằng một dòng tính. Có phải lúc nào cũng có một bậc thang như thế, từ số này lên số kế tiếp? Nhưng trước hết, còn ít giấy thừa phải dùng cho hết đã.

## Bí mật toán học

> Có một số vật và một số lỗi. Với mỗi nhóm lỗi, hãy đếm những vật mắc tất cả các lỗi trong nhóm. $S_j$ là tổng của các số đếm ấy, lấy trên mọi nhóm gồm $j$ lỗi.
>
> **Bất đẳng thức Bonferroni:** gọi $D$ là số vật mắc ít nhất một lỗi. Khi đó $D\le S_1$, $D\ge S_1-S_2$, $D\le S_1-S_2+S_3$, và cứ thế luân phiên. Dừng sau dấu cộng thì tổng không quá nhỏ, dừng sau dấu trừ thì tổng không quá lớn.
>
> **Lý do:** sau $t$ bước, một vật mắc $m\ge1$ lỗi được đếm thừa hoặc thiếu đúng $\binom{m-1}{t}$ lần. Trong cùng một bước, mọi sai lệch đều cùng dấu.
>
> **Chặn hợp:** chia $D\le S_1$ cho số tất cả các trường hợp, ta được: xác suất để ít nhất một trong nhiều biến cố xảy ra không lớn hơn tổng các xác suất của chúng.

Cách đọc các ký hiệu: $D\le S_1$ nghĩa là $D$ nhiều nhất bằng $S_1$, còn $D\ge S_1-S_2$ nghĩa là $D$ ít nhất bằng $S_1-S_2$. $\binom{m-1}{t}$ là số cách chọn $t$ vật trong $m-1$ vật, và bằng $0$ nếu $t$ lớn hơn $m-1$. Biến cố là điều có thể xảy ra hoặc không, còn xác suất là phần mà biến cố ấy chiếm trong các trường hợp có khả năng như nhau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổng riêng | Phép tính bị con tàu cắt ngang | Dừng lại mà vẫn biết được điều gì đó |
| Quá nhiều, quá ít | Đôi ủng trên vạch phấn | Nhốt số thật vào giữa hai số |
| Hàng ngay phía trên | Mỗi số tách thành hai | Biết từng lá bị đếm lệch bao nhiêu |
| Không phải lúc nào cũng gần hơn | Mười lá thư qua trận mưa đá | Đừng tin một tổng chỉ vì tổng ấy dài |
| Chặn hợp | $608$, trước khi hỏi về hai lỗi | Có ngay một câu trả lời không bao giờ quá nhỏ |

## Thử nghĩ xem

1. Một trăm lá thư có $S_1=45$ và $S_2=8$, ngoài ra không ai hỏi gì thêm. Bạn biết gì về số lá bị hỏng? Còn số lá lành lặn?
2. Trong một bao thư, không lá nào mắc quá hai lỗi. Có thể dừng sau bước nào, và vì sao?
3. Trong phòng có hai mươi ba người. Có $253$ cặp, và với mỗi cặp, xác suất trùng ngày sinh là $\frac1{365}$ nếu mọi ngày đều có khả năng như nhau. Chặn hợp nói gì về xác suất để có một cặp trùng ngày sinh?

::: {.answers}
**Lời giải.** 1. Có nhiều nhất $45$ và ít nhất $45-8=37$ lá bị hỏng. Vậy có ít nhất $55$ và nhiều nhất $63$ lá lành lặn. 2. Sau bước 2. Từ đó trở đi, lá mắc một hay hai lỗi đều được đếm đúng một lần, còn $S_3$ và các tổng sau đều bằng $0$. 3. Xác suất ấy nhiều nhất là $\frac{253}{365}$, khoảng $0{,}69$. Điều này đúng nhưng chưa sát. Xác suất chính xác vào khoảng $0{,}51$, và tập P1 sẽ tính. Chặn hợp không cho biết xác suất thật nhỏ hơn bao nhiêu.
:::

## Ghi chú lịch sử

**Người học đàn tìm ra một lỗi.** Carlo Emilio Bonferroni học piano và chỉ huy dàn nhạc ở nhạc viện Torino, cho đến khi cha ông ghi tên cho ông vào ngành toán. Khi còn là sinh viên, ông tìm thấy một lỗi về bài toán tung đồng xu trong cuốn sách của nhà toán học nổi tiếng Émile Borel. Ông viết thư cho Borel và không được trả lời, nhưng đến lần in thứ hai thì lỗi ấy đã biến mất. Năm 1935 và 1936, ông công bố các bất đẳng thức nay mang tên mình. Bất đẳng thức đầu tiên, rằng tổng các xác suất không bao giờ quá nhỏ, thì George Boole đã nhận ra từ trước.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Carlo Emilio Bonferroni", MacTutor.*

**Con cá hồi được hỏi ý kiến.** Năm 2009, bốn nhà khoa học đặt một con cá hồi vào máy chụp não rồi cho cá xem ảnh chụp người. Lúc ấy con cá đã chết. Vậy mà $16$ trong $8064$ điểm nhỏ trên ảnh vẫn sáng lên như thể cá đang suy nghĩ. Mỗi điểm được hỏi riêng một lần, và lần nào cũng có một xác suất nhỏ báo động nhầm. Khi các nhà khoa học tính đến số lượng câu hỏi thì không còn điểm nào sáng nữa. Xác suất nhỏ ở từng câu hỏi có thể thành xác suất lớn cho tất cả các câu, và tổng các xác suất cho biết nhiều nhất là lớn đến đâu.

*Nguồn: C. M. Bennett, A. A. Baird, M. B. Miller và G. L. Wolford, "Neural correlates of interspecies perspective taking in the post-mortem Atlantic Salmon", áp phích hội nghị, 2009.*
