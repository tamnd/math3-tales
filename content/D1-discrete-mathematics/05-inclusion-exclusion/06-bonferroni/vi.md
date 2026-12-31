---
title: Đủ dùng trước giờ tàu chạy
form: 2
quote: "Sáu giờ thì tôi chạy. Có ai bảo tôi là phép tính chưa xong đâu."
by: "Chuyến tàu sáu giờ"
---

Năm giờ rưỡi, bao thư đã nằm trên tàu, tàu đã neo ngoài cảng, còn bác phân thư ca đêm thì đứng trên bến, tay không.

Trong bao có một nghìn lá thư. Trên bờ chưa ai xem qua lá nào, mà đường ra tàu thì ướt. Lá nào bị hỏng cũng phải được thay phong bì trước khi tới cảng sau. Phong bì mới đóng thành hộp một trăm cái, và một chiếc thuyền chèo đã chờ sẵn để chở hộp ra. Nhưng chở mấy hộp? Sáu giờ tàu chạy.

Trên tàu có đèn, và bác phân thư cũng có đèn, vì cửa phòng phân thư mở ngay ra bến. Thế là vẫn hỏi được. Thủy thủ đã lục cả bao thư và ghi lại lỗi của từng lá, nên chỉ cần đếm rồi nháy đèn đáp lại một con số. Chỉ vướng cuốn sổ tín hiệu của cảng. Trong sổ có tín hiệu cho câu "Bao nhiêu lá mắc tất cả các lỗi sau đây?", nhưng không có tín hiệu nào cho mấy chữ "ít nhất một".

![Hình 1. Tàu đáp được, nhưng chỉ hiểu một kiểu câu hỏi.](figs/01-vi.svg)

Có năm loại lỗi: ướt, rách, dấu chân, mất tem và nhòe mực. Vậy có $5$ câu hỏi về một lỗi, $10$ câu về hai lỗi cùng lúc, $10$ câu về ba lỗi, $5$ câu về bốn lỗi và $1$ câu về cả năm, tổng cộng $31$ câu. Mỗi câu, cả hỏi lẫn đáp, mất một phút. Bắt đầu lúc năm giờ rưỡi mà hỏi đủ $31$ câu thì sáu giờ một phút mới xong.

## Phép tính dừng quá sớm

Quy tắc ở mục 5.2 đếm những lá lành lặn. Lá bị hỏng là tất cả những lá còn lại, nên với chúng các dấu phải đảo ngược. Ta viết $S_1$ cho tổng các câu trả lời về một lỗi, $S_2$ cho tổng các câu trả lời về hai lỗi, và cứ thế. Khi đó số lá bị hỏng là

$$S_1-S_2+S_3-S_4+S_5$$

Nếu phép tính dừng giữa chừng, phần đã tính được gọi là **tổng riêng**. Bác phân thư ra đứng bên đèn, Oliver ghi sổ. Đến sáu giờ kém năm, hai người đã hỏi được $25$ câu, và thuyền chèo không thể chờ thêm.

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
| Đèn hỏi: ướt, lại rách?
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

Hãy đọc từng cột từ trên xuống. Sau bước 1, không lá nào được đếm dưới một lần. Sau bước 2, không lá nào được đếm quá một lần. Sau bước 3, lại không lá nào dưới một lần. Trong cùng một bước, các lá chỉ lệch về một phía, nên cái sai của lá này không bù được cho lá kia. Nếu mọi lá hỏng đều được đếm ít nhất một lần thì tổng không thể nhỏ hơn số lá hỏng. Nếu mọi lá đều được đếm nhiều nhất một lần thì tổng không thể lớn hơn.

Vậy tổng riêng thứ nhất, tức kết quả sau bước 1, quá lớn hoặc vừa đúng, tổng riêng thứ hai quá nhỏ hoặc vừa đúng, rồi cứ thế luân phiên. Nhưng bảng này chỉ xét đến năm lỗi. Có phải lúc nào cũng thế không?

## Hàng ngay phía trên

Xét lá mắc bốn lỗi. Theo bảng, sau bốn bước đầu, lá này được đếm lần lượt $4$, $-2$, $2$ và $1$ lần. Đáng lẽ phải là một lần. Vậy lúc đầu thừa $3$, rồi thiếu $3$, rồi thừa $1$, rồi thì đúng. Các số $3$, $3$, $1$, $0$ ấy từ đâu ra?

Lá này có tên trong $4$, $6$, $4$ và $1$ danh sách. Thêm số $1$ vào đầu, là một lần mà lá thư cần được đếm, ta được hàng $1$, $4$, $6$, $4$, $1$ của tam giác Pascal. Giờ thì sau mỗi bước ta ghi xem còn thiếu mấy lần:

$$\begin{aligned}1&=1\\1-4&=-3\\1-4+6&=3\\1-4+6-4&=-1\\1-4+6-4+1&=0\end{aligned}$$

Số $-3$ nghĩa là thừa ba, số $3$ nghĩa là thiếu ba. Bỏ dấu đi thì còn $1$, $3$, $3$, $1$, và cuối cùng là $0$. Đó chính là hàng ngay phía trên trong tam giác.

Hình 3 cho thấy vì sao. Trong tam giác, mỗi số là tổng của hai số ở ngay trên: $4=1+3$, $6=3+3$. Vậy $1-4$ là $1-(1+3)$, chỉ còn lại $-3$. Tiếp đến là $6=3+3$. Số $3$ thứ nhất khử mất $-3$, số $3$ thứ hai ở lại. Ở mỗi bước, phần dư cũ bị khử hết, và chỉ còn đúng số tiếp theo của hàng trên, mang dấu của bước ấy.

![Hình 3. Tách mỗi số thành hai số ở ngay trên. Tất cả khử nhau, chỉ còn mảnh cuối.](figs/03-vi.svg)

Cũng như thế, một lá mắc $m$ lỗi bị đếm thừa sau các bước $1$, $3$, $5$ và bị đếm thiếu sau các bước $2$, $4$, trừ khi đã đúng rồi. Sau bước $t$, phần thừa hay thiếu là số $\binom{m-1}{t}$ của hàng trên. Với lá thư của ta, $m=4$ và $t=2$ thì được $\binom32=3$. Số này bằng $0$ khi $m$ không lớn hơn $t$, nên lá thư ít lỗi thì chỉ vài bước là đã được đếm đúng.

Những điều vừa nói về phép tính dở dang có tên là **bất đẳng thức Bonferroni**.

## Đôi ủng trên vạch phấn

Bây giờ ba con số cho ta biết gì? Nhiều nhất $608$ lá bị hỏng. Ít nhất $301$ lá bị hỏng. Nhiều nhất $414$ lá bị hỏng. Alice kẻ một vạch phấn trên sàn, và bác phân thư đặt một chiếc ủng vào số $301$, chiếc kia vào số $414$. Con số thật phải nằm giữa hai chiếc ủng. Euclid bước tới, ngó chỗ ấy một lát rồi nằm xuống.

![Hình 4. Mỗi hộp là một trăm. Số thật là bao nhiêu thì cũng nằm giữa hai chiếc ủng.](figs/04-vi.svg)

Để biết số hộp thì thế là đủ. Ba hộp thì thiếu, vì cần ít nhất $301$ phong bì. Năm hộp chắc chắn đủ, vì không cần quá $414$ cái. Bốn hộp thì là đánh cuộc. Sáu giờ kém năm, thuyền chèo chở năm hộp rời bến.

Dù vậy bác phân thư vẫn hỏi tiếp, vì bác muốn biết đoạn cuối. Đến sáu giờ, bác có đủ các câu trả lời về bốn lỗi, $S_4=27$, và kết quả thứ tư là $414-27=387$. Rồi tàu lớn kéo còi và đi. Câu trả lời cuối cùng, $S_5=3$, đến lúc sáu giờ một phút, từ một ngọn đèn đang xa dần. Vậy

$$414-27+3=390$$

Có $390$ lá bị hỏng. Bốn hộp cũng đã đủ, nhưng lúc sáu giờ kém năm thì chưa ai biết được điều đó. Trên tàu thừa $110$ phong bì, và đến tận hôm nay thủy thủ tàu ấy vẫn rất chăm viết thư.

![Hình 5. Cả năm kết quả, lần lượt nằm trên rồi nằm dưới số thật.](figs/05-vi.svg)

## Không ai hứa là sẽ gần hơn

Với bao thư này, kết quả sau luôn gần số thật hơn kết quả trước. Quy tắc không hứa thế, mà chỉ cho biết kết quả ấy có thể thừa hay có thể thiếu.

Thử hình dung mười lá thư đi qua một trận mưa đá, và lá nào cũng mắc đủ năm lỗi. Khi đó $S_1=50$, $S_2=100$, $S_3=100$, $S_4=50$, $S_5=10$, và các kết quả lần lượt là $50$, $-50$, $50$, $0$, $10$. Kết quả thứ nhất bảo: trong mười lá, nhiều nhất năm mươi lá bị hỏng. Kết quả thứ hai bảo: ít nhất âm năm mươi lá. Cả hai đều đúng, và chẳng dùng được vào việc gì. Phép tính dở dang chỉ đáng giá khi có ít lá mắc nhiều lỗi. Trong bao thư của ta, một nghìn lá thì chỉ $15$ lá mắc quá ba lỗi, nên kết quả thứ ba chỉ lệch có $24$.

![Hình 6. Mười lá thư, mỗi lá năm lỗi. Số thật là 10, và kết quả thứ hai còn xa số ấy hơn kết quả thứ nhất.](figs/06-vi.svg)

Mười phong bì ở mục 5.3 thì thuộc loại dễ chịu. Ở đó ta đếm những cách không có lỗi nào, nên các danh sách một lỗi mang dấu trừ, và tỉ lệ là $1-1+\frac12-\frac16+\cdots$. Quy tắc vẫn thế: sau dấu cộng thì quá lớn hoặc vừa đúng, sau dấu trừ thì quá nhỏ hoặc vừa đúng. Dừng sau $\frac12$ và sau $-\frac16$, ta thấy từ ba lá thư trở lên, tỉ lệ ấy luôn nằm trong khoảng từ $\frac13$ đến $\frac12$. Thêm hai phần nữa thì từ năm lá trở lên, tỉ lệ nằm trong khoảng từ $0{,}3667$ đến $0{,}3750$.

Kết quả đầu tiên được dùng nhiều nhất, vì chẳng cần hỏi đến cặp nào. Mới sau năm phút, bác phân thư đã biết bảy hộp thì chắc chắn đủ, vì $608$ nhỏ hơn $700$. Với xác suất cũng vậy. Có hai cái chuông báo động, mỗi cái cứ mười đêm lại kêu nhầm một đêm. Thế thì trong mười đêm, nhiều nhất hai đêm có báo động nhầm, và còn ít hơn nếu có đêm cả hai cùng kêu. Điều này gọi là **bất đẳng thức Boole**, hay **chặn hợp**.

## Con đường đã đi

![Hình 7. Từ cuốn sổ tín hiệu đến đôi ủng trên vạch phấn.](figs/07-vi.svg)

Bác phân thư lấy tay áo xóa vạch phấn và lẩm nhẩm, như nói với chính mình:

::: {.verse}
**Quá nhiều, quá ít**

| Cộng vào thì quá tay rồi,
| Bớt đi từng cặp, hỡi ôi, thiếu liền.
| Bộ ba trả lại, tăng lên,
| Lại thừa, nhưng ít hơn phen ban đầu.
| Tàu đi, hỏi nữa còn lâu,
| Vậy con số thật ở đâu bây giờ?
| Hai con số cuối, đôi bờ,
| Số kia nằm giữa, khỏi ngờ vực chi.
:::

Rồi bác pha trà, bày giấy bút lên chiếc bàn dài và mời mọi người tự tay làm thử. Vẫn còn một câu hỏi bỏ ngỏ từ cái đêm tắt đèn. Số của mười lá thư suy ra được từ số của chín lá, chỉ bằng một dòng tính. Có phải lúc nào cũng có một bậc thang như thế, từ số này lên số kế tiếp? Nhưng trước hết, còn ít giấy thừa phải dùng cho hết đã.

## Bí mật toán học

> Có một số thứ và một số lỗi. Với mỗi nhóm lỗi, hãy đếm những thứ mắc tất cả các lỗi trong nhóm. $S_j$ là tổng của các số đếm ấy, lấy trên mọi nhóm gồm $j$ lỗi.
>
> **Bất đẳng thức Bonferroni:** gọi $D$ là số các thứ mắc ít nhất một lỗi. Khi đó $D\le S_1$, $D\ge S_1-S_2$, $D\le S_1-S_2+S_3$, và cứ thế luân phiên. Dừng sau dấu cộng thì tổng riêng không nhỏ hơn $D$, dừng sau dấu trừ thì tổng riêng không lớn hơn $D$.
>
> **Lý do:** sau $t$ bước, một thứ mắc $m\ge1$ lỗi được đếm thừa hoặc thiếu đúng $\binom{m-1}{t}$ lần. Trong cùng một bước, mọi sai lệch đều cùng dấu.
>
> **Bất đẳng thức Boole (chặn hợp):** xác suất để ít nhất một trong nhiều biến cố xảy ra không lớn hơn tổng các xác suất của chúng. Đó là $D\le S_1$ đem chia cho số tất cả các trường hợp.

Cách đọc các ký hiệu: $D\le S_1$ nghĩa là $D$ nhiều nhất bằng $S_1$, còn $D\ge S_1-S_2$ nghĩa là $D$ ít nhất bằng $S_1-S_2$. $\binom{m-1}{t}$ là số cách chọn $t$ thứ trong $m-1$ thứ, và bằng $0$ nếu $t$ lớn hơn $m-1$. Biến cố là điều có thể xảy ra hoặc không, còn xác suất là phần mà biến cố ấy chiếm trong các trường hợp có khả năng như nhau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tổng riêng | Phép tính bỏ dở vì tàu chạy | Dừng lại mà vẫn biết được điều gì đó |
| Quá nhiều, quá ít | Đôi ủng trên vạch phấn | Nhốt số thật vào giữa hai số |
| Hàng ngay phía trên | Mỗi số tách thành hai | Biết từng lá bị đếm lệch bao nhiêu |
| Không phải lúc nào cũng gần hơn | Mười lá thư qua trận mưa đá | Đừng tin một tổng chỉ vì tổng ấy dài |
| Bất đẳng thức Boole | $608$, trước khi hỏi về hai lỗi | Có ngay một câu trả lời không bao giờ quá nhỏ |

## Thử nghĩ xem

1. Một trăm lá thư có $S_1=45$ và $S_2=8$, ngoài ra không ai hỏi gì thêm. Bạn biết gì về số lá bị hỏng? Còn số lá lành lặn?
2. Trong một bao thư, không lá nào mắc quá hai lỗi. Có thể dừng sau bước nào, và vì sao?
3. Trong phòng có hai mươi ba người. Có $253$ cặp, và với mỗi cặp, xác suất trùng ngày sinh là $\frac1{365}$ nếu mọi ngày đều có khả năng như nhau. Bất đẳng thức Boole nói gì về xác suất để có một cặp trùng ngày sinh?

::: {.answers}
**Lời giải.** 1. Có nhiều nhất $45$ và ít nhất $45-8=37$ lá bị hỏng. Vậy có ít nhất $55$ và nhiều nhất $63$ lá lành lặn. 2. Sau bước 2. Từ đó trở đi, lá mắc một hay hai lỗi đều được đếm đúng một lần, còn $S_3$ và các tổng sau đều bằng $0$. 3. Xác suất ấy nhiều nhất là $\frac{253}{365}$, khoảng $0{,}69$. Điều này đúng nhưng chưa sát. Xác suất chính xác vào khoảng $0{,}51$, và tập P1 sẽ tính. Bất đẳng thức Boole không cho biết xác suất thật nhỏ hơn bao nhiêu.
:::

## Ghi chú lịch sử

**Người học đàn tìm ra một lỗi.** Carlo Emilio Bonferroni học piano và chỉ huy dàn nhạc ở nhạc viện Torino, cho đến khi cha ông ghi tên cho ông vào ngành toán. Khi còn là sinh viên, ông tìm thấy một lỗi về bài toán tung đồng xu trong cuốn sách của nhà toán học nổi tiếng Émile Borel. Ông viết thư cho Borel và không được trả lời, nhưng đến lần in thứ hai thì lỗi ấy đã biến mất. Năm 1935 và 1936, ông công bố các bất đẳng thức nay mang tên mình. Riêng bất đẳng thức đầu tiên thì George Boole đã nhận ra từ trước.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Carlo Emilio Bonferroni", MacTutor.*

**Con cá hồi được hỏi ý kiến.** Năm 2009, bốn nhà khoa học đặt một con cá hồi vào máy chụp não rồi cho cá xem ảnh chụp người. Lúc ấy con cá đã chết. Vậy mà $16$ trong $8064$ điểm nhỏ trên ảnh vẫn sáng lên như thể cá đang suy nghĩ. Mỗi điểm được hỏi riêng một lần, và lần nào cũng có một xác suất nhỏ báo động nhầm. Khi các nhà khoa học tính đến số lượng câu hỏi thì không còn điểm nào sáng nữa. Xác suất nhỏ ở từng câu hỏi có thể thành xác suất lớn cho tất cả các câu, và tổng các xác suất cho biết nhiều nhất là lớn đến đâu.

*Nguồn: C. M. Bennett, A. A. Baird, M. B. Miller và G. L. Wolford, "Neural correlates of interspecies perspective taking in the post-mortem Atlantic Salmon", áp phích hội nghị, 2009.*
