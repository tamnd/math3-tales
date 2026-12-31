---
title: Muộn nhất là mấy giờ
form: 2
quote: Tàu dầu đèn vào bến lúc 4 giờ 10, có lẽ thế. Quầy nhận khiếu nại về mọi chữ có lẽ mở lúc 4 giờ 10, chắc chắn thế.
by: Bảng giờ tàu trên bến
---

Trước cửa chòi có ba người đứng đợi, và cả ba đều hỏi về cùng một con tàu, mỗi người một câu khác nhau.

Ông đầu bếp khách sạn muốn biết khả năng tàu vào bến trước hoặc đúng 5 giờ 10 là bao nhiêu, vì như thế ông vẫn kịp thắp đèn. Ông chỉnh đàn muốn biết khả năng tàu vào muộn hơn 6 giờ 10, vì nếu vậy ông thà đi ăn tối trước. Còn cậu bé cọ ván cầu chỉ muốn biết tàu có vào đúng 4 giờ 10 hay không. Cậu đã đánh cuộc với người ta, ai thua thì rửa bát.

Con tàu ấy chở dầu cho mọi ngọn đèn trong thị trấn, nên ai cũng gọi là tàu dầu đèn. Người lái đò gãi bộ râu dưới chiếc mũ vàng. Ba câu hỏi, ba phép tính. Mà sau lưng ông chỉnh đàn đã có thêm người xếp hàng.

## Cuốn sổ của cảng

Giờ tàu đến là 4 giờ 10, và tàu không bao giờ vào sớm hơn. Bến dầu nằm riêng trong một vũng nhỏ có dây xích chắn ngang, đúng 4 giờ 10 xích mới hạ. Các tàu khác đậu ở bến khác, muốn vào lúc nào thì vào. Nếu tàu dầu đèn tới kịp và đợi sẵn trước dây xích, tàu sẽ lướt vào đúng 4 giờ 10. Nếu không kịp thì tàu còn ở ngoài kia, dò đường trong sương. Xưa nay, chậm lắm là 7 giờ 10 tàu đã vào.

Viên quản lý cảng đã ghi lại 200 buổi chiều, và ông thích số má phải phẳng phiu.

| Tàu vào bến lúc nào | Số buổi chiều |
|---|---:|
| đúng 4 giờ 10 | 50 |
| sau 4 giờ 10, muộn nhất 4 giờ 40 | 25 |
| sau 4 giờ 40, muộn nhất 5 giờ 10 | 25 |
| sau 5 giờ 10, muộn nhất 5 giờ 40 | 25 |
| sau 5 giờ 40, muộn nhất 6 giờ 10 | 25 |
| sau 6 giờ 10, muộn nhất 6 giờ 40 | 25 |
| sau 6 giờ 40, muộn nhất 7 giờ 10 | 25 |

![Hình 1. 200 chuyến tàu trong sổ của cảng. Một phần tư dồn vào đúng một thời điểm, số còn lại rải đều trong ba giờ.](figs/01-vi.svg)

Từ đó Alice dựng một mô hình. Với xác suất $\tfrac14$, tàu vào đúng 4 giờ 10. Với xác suất $\tfrac34$, tàu vào muộn hơn, và khi đó mọi thời điểm trong ba giờ có khả năng như nhau. Đây là một giả thiết về con tàu. Cuốn sổ cho ta lý do để tin, chứ chưa phải là chứng minh.

## Lọ đậu khô

Người lái đò có một chiếc lọ muối dưa bỏ không và một túi đậu khô. Ông hình dung lại buổi chiều, cho cả 200 chuyến tàu diễn ra cùng một lúc. Cứ có một tàu vào bến, ông thả một hạt đậu vào lọ.

Đúng 4 giờ 10, 50 hạt đậu rơi rào một cái. Sau đó các hạt rơi lần lượt từng hạt. Muốn biết đến lúc này đã có bao nhiêu tàu vào bến, chỉ cần liếc nhìn chiếc lọ.

![Hình 2. Chiếc lọ ở bốn thời điểm. Mực đậu cho biết bao nhiêu trong số 200 tàu đã vào bến, muộn nhất là lúc ghi dưới lọ.](figs/02-vi.svg)

| Muộn nhất lúc | 4h10 | 4h40 | 5h10 | 5h40 | 6h10 | 6h40 | 7h10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Số tàu đã vào | 50 | 75 | 100 | 125 | 150 | 175 | 200 |
| Phần trong tất cả các tàu | 1/4 | 3/8 | 1/2 | 5/8 | 3/4 | 7/8 | 1 |

Giờ đến những thời điểm nằm giữa. Gọi $t$ là độ trễ tính bằng giờ: $t=0$ là lúc 4 giờ 10, $t=1$ là lúc 5 giờ 10. Thử $t=1$ trước. Các tàu đúng giờ đã vào, đó là một phần tư của tất cả. Các tàu muộn chiếm ba phần tư. Chúng rải đều trong ba giờ, mà mới qua một giờ, nên một phần ba số tàu muộn đã vào. Một phần ba của ba phần tư là một phần tư. Cộng lại được $\tfrac14+\tfrac14=\tfrac12$, đúng như trong bảng.

Với $t$ bất kỳ từ 0 đến 3, trong số tàu muộn đã có $\tfrac t3$ vào bến. So với tất cả các tàu, đó là $\tfrac t3\cdot\tfrac34=\tfrac t4$. Vậy

$$F(t)=\tfrac14+\tfrac t4=\frac{1+t}4$$

Trước 4 giờ 10 chưa tàu nào vào, nên $F(t)=0$ khi $t$ âm. Sau 7 giờ 10 tàu nào cũng đã vào, nên $F(t)=1$ khi $t>3$.

![Hình 3. Hàm phân phối của độ trễ. Trước 4 giờ 10 đường này nằm ở 0, tại đó nhảy lên một phần tư, rồi đi dần lên 1.](figs/03-vi.svg)

Đó là **hàm phân phối**: với mỗi số $t$, hàm này cho xác suất để độ trễ không quá $t$. Một đường cong duy nhất dùng được cho tất cả những người đang xếp hàng.

## Con tàu đi lùi

Oliver tự vẽ một đường cong, không cần đến đậu. Cậu cho đường ấy lên đến lúc năm giờ, rồi thoai thoải hạ xuống về phía tối. Cậu còn giải thích được. Càng khuya càng ít tàu vào bến. Vậy xác suất càng khuya càng nhỏ, và đường cong phải đi xuống.

Người lái đò nhìn tờ giấy rất lâu. "THẾ CẬU ĐUỔI CON TÀU NÀO RA KHƠI?" ông hỏi.

![Hình 4. Đường cong của Oliver bảo rằng lúc 5 giờ 10 có nhiều tàu trong bến hơn lúc 7 giờ 10. Vậy phải có tàu đã đi ra.](figs/04-vi.svg)

Oliver đã lẫn hai câu hỏi với nhau. "Xác suất để tàu vào bến ngay lúc này là bao nhiêu?" thì về tối có thể nhỏ đi. "Xác suất để đến lúc này tàu đã vào bến là bao nhiêu?" thì không thể. Tàu đã vào trước năm giờ thì cũng là đã vào trước sáu giờ. Số tàu của *muộn nhất sáu giờ* gồm đủ số tàu của *muộn nhất năm giờ*, và còn thêm vài chiếc nữa. Tập hợp lớn hơn thì xác suất không bao giờ nhỏ hơn.

![Hình 5. Mỗi dải là tập hợp mọi thời điểm cho đến một giờ nào đó. Dải kéo về bên trái xa bao nhiêu cũng được, kể cả những lúc chưa có tàu nào vào. Dải trước nằm gọn trong dải sau.](figs/05-vi.svg)

Cho nên hàm phân phối không bao giờ đi xuống. Đường này có thể nằm ngang một quãng khi không tàu nào vào, và có thể nhảy. Càng đi xa về bên phải, đường càng sát 1, muốn sát đến đâu cũng được, vì sớm muộn gì tàu nào cũng vào. Càng đi xa về bên trái, đường càng sát 0, vì không có con tàu nào vào sớm hơn mọi thời điểm. Với tàu dầu đèn, đường cong chạm hẳn tới 0 và tới 1.

::: {.verse}
**Đường cong đi xuống**

| Cậu vẽ đường lên dốc,
| Sau năm giờ xuống dần:
| "Khuya rồi, tàu vào bến
| Chỉ còn được vài lần."
|
| Người lái đò hỏi lại:
| "Tàu năm giờ ghé qua,
| Tám giờ còn nằm đó,
| Chiếc nào phải lùi ra?"
|
| Đường đếm tàu đã đến
| Lúc nhảy vọt lên cao,
| Lúc nằm ngang bất động,
| Không tụt xuống lần nào.
:::

## Ba câu trả lời từ một đường cong

Giờ thì hàng người trước chòi vơi đi rất nhanh.

Ông đầu bếp hỏi *muộn nhất 5 giờ 10*. Đó là $F(1)=\tfrac12$. Ông chỉnh đàn hỏi *muộn hơn 6 giờ 10*. Đó là tất cả những gì không thuộc *muộn nhất 6 giờ 10*, tức là $1-F(2)=1-\tfrac34=\tfrac14$. Một bà muốn biết tàu có vào sau 4 giờ 40 và muộn nhất 5 giờ 40 hay không, vì quãng ấy bà đứng bên cửa sổ. Bà lấy số tàu đã vào đến 5 giờ 40, bớt đi số tàu đã vào đến 4 giờ 40: $\tfrac58-\tfrac38=\tfrac14$.

![Hình 6. "Muộn nhất 5 giờ 10" là một độ cao, "muộn hơn 6 giờ 10" là phần còn thiếu cho đủ 1, "ở giữa" là hiệu của hai độ cao, còn "đúng 4 giờ 10" là bước nhảy.](figs/06-vi.svg)

Còn lại cậu bé với chồng bát. *Đúng 4 giờ 10* chính là bước nhảy. Ngay trước 4 giờ 10 đường cong ở 0, đúng 4 giờ 10 ở $\tfrac14$, và hiệu của chúng là xác suất của riêng thời điểm này. Còn ngay trước 5 giờ 10, đường cong đã sát $\tfrac12$, muốn sát đến đâu cũng được. Vậy *đúng 5 giờ 10* chẳng còn lại phần nào, xác suất bằng 0. Chỉ ở chỗ đường cong nhảy, một thời điểm đơn lẻ mới có xác suất khác 0.

Đến chỗ nhảy thì phải đọc thật chậm. *Trước 4 giờ 10* có xác suất 0. *Muộn nhất 4 giờ 10* có xác suất $\tfrac14$. Ông đầu bếp tính thêm một lần: từ 4 giờ 10 đến 5 giờ 10, tức là $F(1)-F(0)=\tfrac12-\tfrac14=\tfrac14$. Nhưng khi trừ như thế, ông đã gạt đi tất cả những tàu vào đúng 4 giờ 10, mà đó lại là những tàu ngoan nhất. Tính cả chúng thì được $\tfrac12$.

| Câu hỏi | Đọc trên đường cong | Xác suất |
|---|---|---:|
| muộn nhất 5 giờ 10 | $F(1)$ | 1/2 |
| muộn hơn 6 giờ 10 | $1-F(2)$ | 1/4 |
| sau 4 giờ 40, muộn nhất 5 giờ 40 | $F(1{,}5)-F(0{,}5)$ | 1/4 |
| đúng 4 giờ 10 | bước nhảy tại 0 | 1/4 |
| từ 4 giờ 10 đến 5 giờ 10, tính cả hai đầu | $F(1)$ trừ giá trị ngay trước 4 giờ 10 | 1/2 |

## Chấm đặc và chấm rỗng

Trên Hình 3, tại 4 giờ 10 có hai chấm: một chấm rỗng ở độ cao 0 và một chấm đặc ở $\tfrac14$. Chấm đặc là giá trị của hàm. Chọn chấm nào có phải là tùy ý không?

Hãy đi từ bên phải về. Sau 4 giờ 10 một giờ, nửa giờ, rồi một phút, đã có bao nhiêu tàu trong bến? Lần nào cũng có đủ một phần tư tàu đúng giờ, cộng thêm một phần $\tfrac t4$ tàu muộn.

![Hình 7. Từ một giờ xuống còn một phút sau 4 giờ 10. Phần tư đúng giờ vẫn nguyên, phần tàu muộn co lại, cuối cùng chẳng còn gì.](figs/07-vi.svg)

Phần tàu muộn tiến tới 0, nên các độ cao hạ dần về $\tfrac14$. Đó cũng là giá trị tại 4 giờ 10, vì vậy chấm đặc nằm ở đó. Hàm phân phối nào cũng thế. Khi quãng thời gian sau bước nhảy ngắn dần, tàu muộn nào rồi cũng bị loại ra. Chẳng hạn tàu muộn một giây thì đã không còn trong *muộn nhất nửa giây sau 4 giờ 10*. Ở lại chỉ có những tàu vào đúng 4 giờ 10. Truyện 1.5 đã cho thấy: khi các tập hợp nhỏ dần, xác suất của chúng tiến tới xác suất của phần còn lại.

Đi từ bên trái thì khác. *Muộn nhất một giây trước 4 giờ 10* có xác suất 0, và mọi lúc sớm hơn cũng thế. Dù đến gần 4 giờ 10 bao nhiêu, ta vẫn thiếu những tàu đúng giờ. Vì vậy bên trái đường cong có thể hở, còn nhìn từ bên phải thì đường cong luôn liền mạch. Ta sẽ cần điều này ở truyện 3.7, khi đọc đường cong theo chiều ngược lại.

## Con đường đã đi

![Hình 8. Một đường cong, và những gì đọc được từ đó mà không cần phép tính mới.](figs/08-vi.svg)

Đường cong có biết hết mọi điều về độ trễ không? Với các khoảng thì ta vừa thấy là có. Với mọi tập hợp khác có thể hỏi đến, điều đó cũng đúng: **hai biến ngẫu nhiên có cùng hàm phân phối thì có cùng phân phối.** Muốn chứng minh phải dựng các tập hợp ấy từ những khoảng, và cần nhiều dụng cụ hơn ta đang có. Sách toán chứng minh điều này ở tập N6, còn từ đây đến đó ta tạm tin.

Đúng 4 giờ 10 dây xích hạ xuống, và chẳng thấy tàu đâu. Cậu bé đi rửa bát. Alice để ý thấy cậu đếm đĩa: một, hai, ba, và giữa hai chiếc đĩa không bao giờ có nửa chiếc nào. Nếu một con số chỉ đi từng bước nguyên như thế thì hàm phân phối có hình gì?

## Bí mật toán học

> **Hàm phân phối** của biến ngẫu nhiên $X$ là
>
> $$F(x)=\mathbb P(X\le x)\qquad\text{với mỗi số thực }x.$$
>
> 1. $F$ không giảm: nếu $a\le b$ thì $F(a)\le F(b)$.
> 2. $F(x)$ tiến tới $0$ khi $x\to-\infty$ và tiến tới $1$ khi $x\to\infty$.
> 3. $F$ **liên tục phải**: khi $x$ giảm về $a$ thì $F(x)$ tiến tới $F(a)$.
>
> Gọi $F(a-)$ là giới hạn bên trái. Khi đó $F(a-)=\mathbb P(X<a)$, và với $a<b$
>
> $$\begin{gathered}\mathbb P(X=a)=F(a)-F(a-),\\ \mathbb P(X>a)=1-F(a),\\ \mathbb P(a<X\le b)=F(b)-F(a),\\ \mathbb P(a\le X\le b)=F(b)-F(a-).\end{gathered}$$

Cách đọc các ký hiệu: $\mathbb P(X\le x)$ là xác suất để số ngẫu nhiên $X$ không vượt quá số cố định $x$. Nhiều giáo trình ở Việt Nam định nghĩa $F(x)=\mathbb P(X<x)$. Khi đó hàm liên tục trái, và tại bước nhảy chấm đặc nằm ở dưới. Cả hai cách đều đúng, chỉ cần biết sách mình đọc dùng cách nào. $x\to\infty$ nghĩa là $x$ lớn lên vượt mọi giới hạn, còn $F(a-)$, đọc là "F tại a trừ", là độ cao ngay sát bên trái $a$. Viết $F(t)$ hay $F(x)$ đều được, chỉ có chỗ mà ta đọc trên đường cong mới quan trọng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Hàm phân phối | Lọ đậu khô | Một đường cong cho mọi câu hỏi kiểu "muộn nhất lúc nào" |
| Không bao giờ đi xuống | Con tàu đi lùi | Nhận ra ngay một đường cong sai |
| Muộn hơn | Phần còn thiếu cho đủ 1 | Trả lời mà không cần phép tính mới |
| Ở giữa | Hiệu của hai độ cao | Tính xác suất của mỗi khoảng |
| Bước nhảy | Dây xích hạ lúc 4 giờ 10 | Thấy xác suất của một thời điểm |
| Chấm đặc | Phần tư đúng giờ vẫn nguyên, phần tàu muộn co lại | Phân biệt "trước" với "muộn nhất" |

## Thử nghĩ xem

1. Một con xúc xắc cân đối cho số $X$. $F(4{,}7)$ bằng bao nhiêu? Bước nhảy tại $4{,}7$ lớn bao nhiêu?
2. Từ 5 giờ 10 đến 5 giờ 40, sương không cho tàu nào qua, còn những lúc khác tàu vẫn vào như trước. Trong nửa giờ ấy đường cong trông thế nào?
3. Oliver vẽ một đường cong bắt đầu từ 0, đi lên không nhảy, rồi dừng ở độ cao 0,9 cho mọi giờ về sau. Đường ấy nói gì về con tàu?

::: {.answers}
**Lời giải.** 1. "Không quá 4,7" nghĩa là 1, 2, 3 hoặc 4, nên $F(4{,}7)=\tfrac46=\tfrac23$. Bước nhảy ở đó bằng 0, vì xúc xắc không bao giờ ra 4,7. 2. Đường nằm ngang. Đến 5 giờ 40, số tàu đã vào không nhiều hơn so với lúc 5 giờ 10. Đoạn nằm ngang nghĩa là con số không bao giờ rơi vào quãng đó. 3. Với xác suất 0,1, tàu sẽ không bao giờ vào, dù có đợi bao lâu. Khi đó độ trễ không phải lúc nào cũng là một số, và đường cong ấy không phải là hàm phân phối: càng về bên phải, đường cong phải càng sát 1, muốn sát đến đâu cũng được.
:::

## Ghi chú lịch sử

**Một điểm của đường cong trên bản tin.** Khi công bố tỉ lệ tàu đúng giờ, một hãng đường sắt đang đọc hàm phân phối của mình tại một chỗ. Ở Đức, một chuyến tàu được coi là đúng giờ nếu trễ không quá 5 phút 59 giây. Tháng 11 năm 2026, hãng Deutsche Bahn công bố 55,0 phần trăm cho tàu đường dài và 85,6 phần trăm cho tàu khu vực. Vậy 55,0 phần trăm là độ cao của đường cong tại 5 phút 59 giây, tính từ các chuyến tàu của một tháng. Con số ấy không cho biết 45,0 phần trăm còn lại trễ bao lâu. Muốn biết phải có phần đường cong ở xa hơn về bên phải.

*Nguồn: Deutsche Bahn, "Erläuterung Pünktlichkeitswerte für den November 2026", deutschebahn.com, đọc ngày 31 tháng 12 năm 2026.*
