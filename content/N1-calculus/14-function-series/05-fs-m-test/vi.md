---
title: Ngân sách của thợ làm mô hình
form: 2
quote: "Viện bảo tàng muốn đặt hàng không có hồi kết thì cứ đặt. Nhưng tiền thì phải có tổng."
by: "Bác Vessolm, trang đầu sổ chi tiêu"
---

Cuốn sổ chi tiêu của bác Vessolm có dây buộc, để gió khỏi lật trang. Trang mới nhất chép đơn đặt hàng của viện bảo tàng: *Một ngọn đồi, dài một mét. Đắp bằng những lớp mỏng. Mỗi tối thêm một lớp. Không có lớp cuối cùng.* Viện muốn có giấy cam kết rằng ngọn đồi sẽ nên hình nên dạng, không có bước nhảy. Và họ muốn có giấy ấy trước buổi tối đầu tiên.

Các lớp được làm bằng lược. Tối thứ nhất, bác Vessolm lấy chiếc lược một răng thật rộng chải qua lớp thạch cao của một tấm nền dày, tối thứ hai dùng lược hai răng, tối thứ $k$ dùng lược $k$ răng. Chiếc lược không thêm chút thạch cao nào, khoét chỗ này thì vun sang chỗ bên cạnh. Vậy *lớp* ở đây là thay đổi do một buổi tối gây ra, có chỗ cao lên, có chỗ thấp xuống. Tại chỗ $x$, tính bằng mét, tối thứ $k$ làm độ cao thay đổi một lượng

$$\frac{10}{k^2}\,\sin(2\pi kx)\ \text{xentimét}.$$

Chỗ nào số này lớn hơn 0 thì mặt đất cao lên, nhỏ hơn 0 thì thấp xuống. Sin không bao giờ quá 1 và không bao giờ dưới $-1$. Vậy tối thứ nhất không chỗ nào thay đổi quá 10 xentimét, tối thứ hai không quá 2,5, tối thứ ba không quá khoảng 1,11, còn tối thứ mười không quá một milimét.

![Hình 1. Những thay đổi của tối 1, 2, 3 và 4. Sóng mịn dần và thấp dần.](figs/01-vi.svg)

| Sau tối thứ | Độ cao tại 0,1 (cm) | tại 0,25 | tại 0,4 |
|---:|---:|---:|---:|
| 1 | 5,88 | 10,00 | 5,88 |
| 5 | 9,68 | 9,29 | 4,19 |
| 10 | 9,10 | 9,21 | 4,23 |
| 100 | 9,24 | 9,16 | 4,25 |

## Ngọn đồi chưa ai thấy

Cậu Oliver định cầm một cái ghim đi dọc tấm ván. "Ở mỗi chỗ ta có một tổng vô hạn," cậu nói. "Chương 4 đã dạy cách kiểm tra những tổng như vậy. Ta kiểm tra từng chỗ một, chỗ nào cũng được thì ngọn đồi là một ngọn đồi hẳn hoi."

Dù cậu có đi hết được vô số chỗ, như thế vẫn chưa đủ. Ta đã gặp những mô hình trơn, ở chỗ nào cũng ổn định, mà bản vẽ lại có vách đá (Truyện 14.1). Muốn bản vẽ không có bước nhảy, các mô hình cần một ngày chung: khe hở cho phép hẹp đến đâu cũng có một ngày mà từ đó trở đi, khe hở so với bản vẽ ở mọi chỗ cùng lúc đều hẹp hơn mức ấy. Nói theo sách, chuỗi phải **hội tụ đều** (Truyện 14.2).

Nhưng làm sao đo khe hở so với một bản vẽ chưa ai có? Ta chỉ biết các lớp. Cô bé Alice còn đang nghĩ thì bác Vessolm đã lật sang trang mới. Mỗi tối bác chỉ ghi một con số: thay đổi *lớn nhất* mà tối ấy có thể gây ra ở bất cứ đâu trên ván. Ở đâu thì bác không hỏi. Đó là **ngân sách** của lớp ấy.

| Tối thứ | Ngân sách (cm) | Đã dùng đến lúc này | Tất cả phần còn lại |
|---:|---:|---:|---:|
| 1 | 10 | 10,00 | chưa đến 10 |
| 5 | 0,4 | 14,64 | chưa đến 2 |
| 10 | 0,1 | 15,50 | chưa đến 1 |
| 100 | 0,001 | 16,35 | chưa đến 0,1 |

Cột cuối cần một lý do, vì còn vô số số nữa sắp tới. Với $k\ge2$, tích $k\cdot k$ lớn hơn $(k-1)\cdot k$, cho nên

$$\frac{10}{k^2}<\frac{10}{(k-1)k}=\frac{10}{k-1}-\frac{10}k.$$

Hãy viết các vế phải ra, bắt đầu từ tối thứ 6:

$$\Big(\frac{10}5-\frac{10}6\Big)+\Big(\frac{10}6-\frac{10}7\Big)+\Big(\frac{10}7-\frac{10}8\Big)+\cdots$$

Ngoặc này bớt đi bao nhiêu thì ngoặc sau trả lại bấy nhiêu. Cộng đến đâu thì cũng chỉ còn nhiều nhất là số đầu tiên, $\frac{10}5=2$. Vậy sau tối thứ 5, phần còn lại chưa đến 2 xentimét, và cũng như thế, sau tối thứ $n$ chưa đến $\frac{10}n$. Cả ngân sách có một tổng.

![Hình 2. Ngân sách của các tối, xếp cạnh nhau. Sau tối thứ 5, phần còn lại chưa đến 2 xentimét.](figs/02-vi.svg)

## Phần dư như nhau ở mọi chỗ

Bây giờ bạn hãy đến một chỗ $x$ bất kỳ và chỉ nhìn những thay đổi tại đó. Mỗi thay đổi nhiều nhất bằng ngân sách của tối ấy. Ngân sách có tổng. Vậy theo tiêu chuẩn so sánh của Chương 4, tổng các thay đổi tại chỗ này hội tụ. Dù mọi thay đổi đều là đắp thêm thì tổng ấy vẫn hội tụ. Sách gọi như thế là hội tụ tuyệt đối. Chỗ nào cũng thế, nên bản vẽ là có thật.

Tại chỗ $x$, mô hình của tối thứ $n$ còn cách bản vẽ bao xa? Phần thiếu là những thay đổi về sau. Gộp cả lại, chúng nhiều nhất bằng phần ngân sách còn lại, tức chưa đến $\frac{10}n$ xentimét. Trong con số này không có $x$. Ngân sách còn lại bao nhiêu thì chỗ nào cũng bấy nhiêu, và số ấy tiến về 0. Vậy có ngày chung: từ tối thứ 10, mô hình không chỗ nào cách bản vẽ đến một xentimét, từ tối thứ 100 thì không chỗ nào đến một milimét. Bác Vessolm biết điều đó khi chưa chạm vào chiếc lược nào.

Đó là **tiêu chuẩn Weierstrass**, hay còn gọi là tiêu chuẩn M. Nếu mỗi lớp có một độ dày lớn nhất, và tất cả các độ dày lớn nhất ấy cộng lại có tổng, thì tổng các lớp hội tụ đều.

![Hình 3. Ngọn đồi sau tối thứ 5 và dải trải 2 xentimét về mỗi phía. Mọi ngọn đồi về sau, kể cả bản vẽ, đều nằm trong dải.](figs/03-vi.svg)

::: {.verse}
**Sổ chi tiêu**

| Mỗi đêm một số ghi vào,
| Chỗ dày nhất ấy, chỗ nào mặc ai.
| Cộng đi cộng lại thật dài,
| Thành ra một tổng, ngày mai yên lòng.
|
| Đồi kia chưa thấy đường cong,
| Mà còn bao nữa đã đong được rồi.
| Chỗ cao chỗ thấp trên đồi
| Cùng chung phần ấy, chẳng đòi nhiều hơn.
:::

## Viện bảo tàng được những gì?

Mỗi lớp là một đường sin không có bước nhảy, và cộng hữu hạn lớp như thế cũng không có. Nhờ ngày chung, bản vẽ cũng không có bước nhảy (Truyện 14.3). Lời cam kết thứ nhất viết được rồi.

Viện còn hỏi cân nặng, để lo sàn nhà bên dưới. Có ngày chung thì được phép cân bản vẽ bằng cách cân lần lượt từng lớp (Truyện 14.4). Với loại tường của bác Vessolm, một mét nhân một xentimét thì nặng một kilôgam. Trên cả tấm ván, chiếc lược chỉ dời thạch cao đi lại, nên tấm nền vẫn nặng như cũ. Nhưng phải biết bao nhiêu dồn sang nửa bên trái, từ 0 đến 0,5. Nếu $k$ chẵn, ở đó có bao nhiêu ụ thì có bấy nhiêu hõm, to bằng nhau, nên lớp ấy không thêm gì vào cân nặng. Nếu $k$ lẻ thì dư ra một ụ, rộng $\frac1{2k}$ mét, cao $\frac{10}{k^2}$ xentimét, và tích phân của ụ ấy là $\frac{10}{\pi k^3}$ kilôgam. Những số đầu tiên là 3,183, rồi 0,118, 0,025 và 0,009. Tất cả cộng lại, nửa bên trái nặng thêm khoảng 3,35 kilôgam, và nửa bên phải nhẹ đi chừng ấy.

![Hình 4. Nửa bên trái của ngọn đồi, cân từng lớp một. Các lớp chẵn không góp gì.](figs/04-vi.svg)

## Những gì ngân sách không trả nổi

Câu hỏi cuối của viện là về độ dốc. Độ dốc của lớp $k$ là

$$\frac{20\pi}{k}\,\cos(2\pi kx)$$

xentimét trên mỗi mét, lớn nhất vào khoảng $\frac{62{,}8}k$. Các số $1+\frac12+\frac13+\cdots$ không có tổng (Chương 4). Vậy ngân sách cho độ dốc là vô tận, và tiêu chuẩn này không hứa gì. Tại $x=0$ mọi cosin đều bằng 1, và ở đó tổng các độ dốc quả thật vượt qua mọi con số. Giá như bác Vessolm chỉ chải sâu $\frac{10}{k^3}$ thì ngân sách cho độ dốc là $\frac{62{,}8}{k^2}$, có tổng hẳn hoi, và ngọn đồi có độ dốc ở mọi chỗ.

Còn hai cái bẫy nữa. Bẫy thứ nhất là một ngân sách thay đổi theo vị trí. Lấy những lớp dày $x^k$ xentimét, với $k=0,1,2,\ldots$, trên tấm ván từ 0 đến 1 nhưng không kể mép 1. Tại từng chỗ, các lớp có tổng: 2 xentimét tại 0,5, 10 tại 0,9, 100 tại 0,99. Nhưng sát mép, lớp nào cũng gần 1 bao nhiêu tùy ý. Ngân sách của mỗi lớp là 1, mà $1+1+1+\cdots$ thì không có tổng. Trên khúc ngắn hơn, từ 0 đến 0,9, ngân sách của lớp $k$ là $0{,}9^k$, và ở đó mọi chuyện đều ổn.

![Hình 5. Các lớp x mũ k. Trên cả tấm ván, lớp nào cũng cần ngân sách 1. Trên khúc đến 0,9, ngân sách nhỏ dần. Vòng tròn rỗng cho biết mép không thuộc về ván.](figs/05-vi.svg)

Bẫy thứ hai là đọc ngược tiêu chuẩn. Hãy trải những lớp phẳng, chỗ nào cũng dày như nhau: đắp 1 xentimét, bớt $\frac12$, đắp $\frac13$, bớt $\frac14$. Độ cao ổn định (Chương 4), và vì mọi chỗ như nhau nên có ngày chung. Thế nhưng ngân sách $1+\frac12+\frac13+\cdots$ không có tổng. Ngân sách cứ tính trọn độ dày từng lớp, chẳng biết có lớp bù lớp trừ. Vậy ngân sách không có tổng chưa có nghĩa là ngọn đồi hỏng. Khi ấy tiêu chuẩn không nói gì cả.

## Con đường đã đi

![Hình 6. Mỗi lớp một con số. Có tổng thì ngọn đồi có những lời cam kết, không có tổng thì tiêu chuẩn im lặng.](figs/06-vi.svg)

Viện bảo tàng ký tên. Một tuần sau họ gửi đơn thứ hai, kèm bản vẽ các lớp: lần này không phải sóng mà toàn đường gấp khúc, lớp đầu cao nửa mét, lớp sau thấp bằng nửa lớp trước và dày răng gấp đôi. Bác Vessolm nhẩm $\frac12+\frac14+\frac18+\cdots$ rồi viết: "Không có bước nhảy, tôi cam kết." Sau đó bác nhìn bản vẽ rất lâu. Trên ngọn đồi này, liệu có chỗ nào kê vừa một cây thước không?

## Bí mật toán học

> **Tiêu chuẩn M của Weierstrass.** Cho các hàm số $u_k$ trên tập $D$, và các số $M_k$ sao cho $|u_k(x)|\le M_k$ với mọi $x$ thuộc $D$. Nếu $\sum M_k$ hội tụ thì $\sum u_k(x)$ hội tụ tuyệt đối và hội tụ đều trên $D$.
>
> **Lý do.** Với $m>n$ và mọi $x$ thuộc $D$: $\Big|\sum_{k=n+1}^m u_k(x)\Big|\le\sum_{k=n+1}^m M_k$. Vế phải không phụ thuộc vào $x$, và nhỏ tùy ý khi $n$ lớn.
>
> **Hệ quả.** Nếu mọi $u_k$ liên tục thì tổng liên tục. Trên đoạn $[a;b]$ được phép lấy tích phân từng số hạng: $\int_a^b\sum u_k=\sum\int_a^b u_k$.
>
> **Với độ dốc.** Nếu các $u_k$ có đạo hàm liên tục trên $[a;b]$, $\sum u_k$ hội tụ tại một điểm của $[a;b]$, và $\sum u_k'$ hội tụ đều trên $[a;b]$, chẳng hạn nhờ tiêu chuẩn M, thì $\big(\sum u_k\big)'=\sum u_k'$.

Hàm số $u_k$ là lớp thứ $k$, còn $M_k$ là ngân sách của lớp ấy, một con số cho mọi chỗ. Mô hình của tối thứ $n$ là tổng riêng $u_1(x)+\cdots+u_n(x)$. Nói một *chuỗi* hội tụ đều nghĩa là các tổng riêng ấy hội tụ đều. Số $M_k$ tốt nhất là $\sup|u_k|$, nhưng lấy số nào lớn hơn cũng được, miễn là tổng còn hữu hạn. Tiêu chuẩn này là điều kiện đủ, không phải điều kiện cần.

## Sổ tay của Alice

| Ý | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Ngân sách của một lớp | Một con số trong sổ, không ghi vị trí | Thay vô số tổng bằng một tổng duy nhất |
| Phần dư của ngân sách | Dải rộng như nhau ở mọi chỗ | Thấy ngày chung khi chưa biết bản vẽ |
| Từng lớp một | Danh sách các số kilôgam | Lấy tích phân một tổng theo từng số hạng |
| Độ dốc có ngân sách riêng | $\frac{62{,}8}k$ không có tổng | Hỏi lại trước khi lấy đạo hàm từng số hạng |
| Một con số cho mọi chỗ | $x^k$ ở sát mép ván | Nhận ra một ngân sách đổi theo từng chỗ |
| Đủ, không phải cần | Đắp, bớt, đắp, bớt những lớp phẳng | Không chê một tổng chỉ vì tiêu chuẩn im lặng |

## Thử nghĩ xem

1. Lớp $k$ dày $\frac{3}{2^k}\cos(kx)$ xentimét, với $k=1,2,3,\ldots$ và mọi $x$. Ngân sách là gì, tổng bằng bao nhiêu, và tổng các lớp có bước nhảy ở đâu không?
2. Sau bao nhiêu tối thì chắc chắn ngọn đồi của viện bảo tàng ở mọi chỗ cách bản vẽ chưa đến 0,05 xentimét?
3. Oliver tìm được cho mỗi chỗ $x$ một ngân sách $M_k(x)$ có tổng hữu hạn. Cậu có được dùng tiêu chuẩn này không?

::: {.answers}
**Lời giải.** 1. Ngân sách là $\frac3{2^k}$, vì cosin có độ lớn không quá 1. Tổng là $\frac32+\frac34+\frac38+\cdots=3$. Chuỗi hội tụ đều, lớp nào cũng liên tục, nên không có bước nhảy ở đâu cả. 2. Sau 200 tối, vì khi ấy phần còn lại chưa đến $\frac{10}{200}=0{,}05$. 3. Không. Tiêu chuẩn cần một con số cho mọi chỗ. Với $M_k(x)=x^k$ trên tấm ván không kể mép, chỗ nào cũng có tổng hữu hạn, vậy mà vẫn không có ngày chung.
:::

## Ghi chú lịch sử

**Thầy giáo ở xa mọi thư viện.** Karl Weierstrass, người mà tiêu chuẩn này mang tên, dạy học ở Deutsch Krone từ năm 1842 và ở Braunsberg từ năm 1848. Ngoài toán, ông phải dạy vật lý, thực vật, địa lý, lịch sử, tiếng Đức, viết chữ đẹp và cả thể dục. Về sau ông nhắc đến nỗi "buồn tẻ và chán ngán triền miên" của những năm ấy, không có đồng nghiệp nào làm toán, cũng không có thư viện. Năm 1854, một bài báo của ông trên tạp chí Crelle khiến ông nổi tiếng ngay, và đại học Königsberg trao cho ông bằng tiến sĩ danh dự. Sau này, trong các bài giảng ở Berlin, ông xây dựng những tiêu chuẩn cho sự hội tụ của chuỗi.

*Nguồn: "Karl Theodor Wilhelm Weierstrass", MacTutor History of Mathematics Archive.*
