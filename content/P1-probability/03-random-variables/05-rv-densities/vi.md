---
title: Không phải cơ may mà là độ dày
form: 2
quote: Về con số một rưỡi, chúng tôi đã nhận được một lá đơn rưỡi. Nửa lá sau là để phàn nàn về con dấu.
by: Văn phòng cảng
---

Oliver thay cổ áo sạch để ngồi viết đơn khiếu nại. Trong chòi có treo một tờ giấy, trên đó Alice đã tính giờ vào bến của tàu thư, và bên cạnh chỗ 4 giờ 10 ghi con số 1,5. Xác suất một rưỡi, Oliver viết, là trái mọi phép tắc. Xác suất lớn nhất cũng chỉ bằng 1. Cậu yêu cầu viên quản lý cảng cho gỡ tờ giấy xuống, hoặc phải giải thích.

Lá đơn đi theo chuyến đò kế tiếp. Trong lúc chờ trả lời, mọi người có thời gian ngồi xem kĩ tờ giấy.

## Bốn đống trong sổ của cảng

Tàu thư phải vào bến lúc 4 giờ 10. Tàu thường sớm một chút hoặc muộn một chút, nhưng không bao giờ lệch quá nửa giờ. Về 320 chuyến tàu thư, sổ của cảng ghi:

| Giờ vào bến | từ 3.40 | từ 3.55 | từ 4.10 | từ 4.25 |
|---|---:|---:|---:|---:|
| Số tàu trong mười lăm phút ấy | 50 | 110 | 110 | 50 |
| Phần trong tất cả các tàu | 5/32 | 11/32 | 11/32 | 5/32 |

Trông không giống chuyến đò trưa ở truyện 3.4. Ở đó xác suất đứng thành cột tại 0, 1, 2 và 3. Ở đây không thời điểm nào có cột. Nếu nhìn đồng hồ đủ kĩ thì trong cả cuốn sổ không có hai chuyến tàu nào vào đúng cùng một lúc. Đồng hồ càng tinh thì các đống càng vỡ ra thành những đống nhỏ hơn, rồi nhỏ hơn nữa.

Vì thế Alice không hỏi có bao nhiêu xác suất nằm *tại* một thời điểm. Cô hỏi xác suất được *trải ra* thế nào.

## Phết mứt lên ổ bánh dài một giờ

Hãy hình dung một ổ bánh mì bắt đầu từ 3 giờ 40 và kết thúc lúc 4 giờ 40. Toàn bộ xác suất, tức là 1, là một hũ mứt. Phải phết hết hũ mứt ấy lên bánh. Không cần phết đều tay. Quanh 4 giờ 10 thì phết dày, càng ra hai đầu càng mỏng, sao cho khớp với cuốn sổ.

Gọi $x$ là độ trễ tính bằng giờ: $x=0$ là 4 giờ 10, hai đầu bánh là $-\tfrac12$ và $\tfrac12$. Hình đơn giản nhất cao nhất ở giữa và hạ xuống 0 ở hai đầu là $c\left(\tfrac14-x^2\right)$, với một số $c$ nào đó. Mứt có đúng hình này hay không thì đó là một giả thiết, và Alice chọn vì hình ấy đơn giản.

Nhưng $c$ thì không được chọn tùy ý, vì phải dùng vừa hết hũ mứt. Diện tích dưới một đường cong là thứ ta nhận được từ nhiều tấm ván hẹp dựng sát nhau, khi các tấm ván hẹp dần mãi. Đó là tích phân của tập N1. Với $\tfrac14-x^2$, từ đầu này đến đầu kia, tích phân cho $\tfrac14-\tfrac1{12}=\tfrac16$. Vậy $c$ phải bằng 6, và độ dày là

$$f(x)=6\left(\tfrac14-x^2\right)=\tfrac32-6x^2$$

![Hình 1. Mứt trên ổ bánh. Bốn hình chữ nhật là cuốn sổ của cảng, diện tích mỗi hình bằng phần ghi trong bảng. Đường cong là mô hình của Alice. Cả hai đều có diện tích 1.](figs/01-vi.svg)

Giữa hai thời điểm có bao nhiêu mứt? Đó chính là xác suất để tàu vào bến trong quãng ấy. Theo quy tắc của N1, diện tích từ 0 đến $x$ là $\tfrac32x-2x^3$. Với mười lăm phút ngay sau 4 giờ 10, tức là $x=\tfrac14$, ta được $\tfrac38-\tfrac1{32}=\tfrac{11}{32}$, khoảng 0,34. Trong sổ có 110 chuyến trên 320, cũng là $\tfrac{11}{32}$.

Một hàm như $f$ gọi là **hàm mật độ**. Hàm này không bao giờ âm, và toàn bộ diện tích phía dưới bằng 1. **Xác suất của một khoảng là diện tích nằm trên khoảng ấy.**

![Hình 2. Xác suất từ 4 giờ 10 đến 4 giờ 25 là phần diện tích đậm. Một thời điểm đơn lẻ là một vạch không có bề rộng, dưới vạch ấy không có diện tích nào.](figs/02-vi.svg)

Còn riêng thời điểm 4 giờ 10? Đó là một mẩu vụn không có bề rộng. Mứt ở đó cao thật, nhưng bề rộng đã bằng 0 thì chẳng có chút mứt nào nằm lên được. Xác suất của thời điểm ấy bằng 0. Vì vậy tính cả hai đầu của một khoảng hay không thì kết quả vẫn thế.

::: {.verse}
**Một hũ mứt**

| Hũ mứt phết một giờ,
| Đầu mỏng, giữa thì cao.
| Dày mỏng gì cộng lại
| Vẫn một hũ, không hao.
|
| Cắt một lát, có mứt,
| Cắt mỏng, mứt vơi dần.
| Lát không có bề rộng
| Thì chẳng được chia phần.
|
| Nhìn mứt cao mấy đốt
| Chưa biết được bao nhiêu.
| Nhân thêm bề ngang lát
| Mới hay ít hay nhiều.
:::

## Lúc 4 giờ 10 mứt dày bao nhiêu?

Vậy con số 1,5 nghĩa là gì? Hãy lấy một khúc bánh có 4 giờ 10 nằm chính giữa, xem trên đó có bao nhiêu mứt, rồi chia cho chiều dài của khúc bánh tính bằng giờ. Sau đó lấy khúc ngắn hơn.

| Chiều dài khúc bánh | Xác suất của khúc | Xác suất tính cho một giờ |
|---:|---:|---:|
| 60 phút | 1 | 1 |
| 30 phút | 0,6875 | 1,375 |
| 12 phút | 0,296 | 1,48 |
| 6 phút | 0,1495 | 1,495 |
| 2 phút | 0,04998 | 1,4994 |

![Hình 3. Những khúc bánh quanh 4 giờ 10, càng lúc càng ngắn. Xác suất của khúc tiến về 0. Xác suất tính cho một giờ tiến tới 1,5.](figs/03-vi.svg)

Cột giữa tiến về 0, đúng như phải thế. Cột bên phải tiến tới 1,5. Vậy 1,5 là một độ dày: **xác suất tính cho một giờ**. Giả sử suốt một giờ mứt đều dày như ở chỗ 4 giờ 10 thì phải cần một hũ rưỡi. Nhưng không đâu mứt dày như thế lâu đến vậy. Một người đạp xe có thể chạy 30 kilômét một giờ trong năm phút, và chẳng ai hỏi ông ta để 30 kilômét ấy ở đâu.

Quanh 4 giờ 10, độ dày giúp tính nhẩm rất tiện. Với một khúc ngắn, xác suất gần bằng độ dày nhân chiều dài. Hai phút là $\tfrac1{30}$ giờ, nên được $1{,}5\cdot\tfrac1{30}=0{,}05$, còn bảng ghi 0,04998. Với khúc dài thì không dùng được, vì dọc đường độ cao đã thay đổi.

## Thư trả lời của viên quản lý cảng

Thư trả lời có đóng dấu. Ở cảng, thư viết, người ta xem đồng hồ theo phút. Đã có người kiểm tra lại con số, và tính cho mỗi phút thì được 0,025. Con số này không lớn hơn 1, nên không thấy lí do gì để khiếu nại. Bên dưới, bằng nét chữ thật nhỏ, ông viết thêm rằng tính cho mỗi ngày thì được 36, nhưng xin đừng đồn ra trong thị trấn.

Ông chỉ đổi đơn vị. Một giờ có 60 phút, nên mỗi phút được một phần sáu mươi số mứt của một giờ: $1{,}5:60=0{,}025$. Một ngày có 24 giờ, và $1{,}5\cdot24=36$. Ổ bánh, mứt và mọi xác suất đều như nhau trong cả ba cách. Hai phút quanh 4 giờ 10 vẫn có xác suất $2\cdot0{,}025=0{,}05$.

![Hình 4. Cùng một ổ bánh, vẽ ba lần. Số ghi trên trục đứng thay đổi theo đơn vị. Diện tích vẫn bằng 1.](figs/04-vi.svg)

Xác suất không có đơn vị. Độ dày thì có, và nếu không nói đơn vị thì con số 1,5 chẳng cho biết điều gì.

## Hai đường cong cho một con tàu

Ở truyện 3.3, mọi câu hỏi đều được hàm phân phối $F$ trả lời, đó là xác suất để *đến lúc ấy* tàu đã vào bến. Với tàu thư, $F(x)$ là tất cả số mứt nằm bên trái $x$. Đến 4 giờ 10 là nửa hũ, vì hai bên giống hệt nhau. Sau đó cộng thêm diện tích đã tính ở trên:

$$F(x)=\tfrac12+\tfrac32x-2x^3$$

Đi thêm một quãng nhỏ, dài $h$ giờ, ta được thêm mứt của một lát mỏng, khoảng $f(x)\cdot h$. Vì thế chỗ nào mứt dày thì $F$ dốc, chỗ nào mứt mỏng thì $F$ hầu như không lên. Độ dày là độ dốc của $F$: $F'(x)=f(x)$, ở mọi chỗ mà $f$ không nhảy. Ở trường người ta gọi độ dốc ấy là đạo hàm.

![Hình 5. Phía trên là độ dày, phía dưới là số mứt đếm dồn từ bên trái. Chỗ nào mứt cao nhất thì đường phía dưới dốc nhất.](figs/05-vi.svg)

Đi chiều nào cũng được. Từ độ dày, gom dần lại thì có $F$; từ $F$, lấy độ dốc thì có độ dày. Có lần cậu bé cọ ván cầu liếm mất mứt ở đúng chỗ 4 giờ 10, chỉ đúng cái vạch không có bề rộng ấy. Không diện tích nào thay đổi, và cũng không xác suất nào thay đổi. Vì vậy một biến ngẫu nhiên có thể có nhiều hàm mật độ: tại vài điểm đơn lẻ, hàm nhận giá trị nào cũng được.

## Những ổ bánh khác

Có vài ổ bánh ta sẽ còn gặp lại nhiều lần.

| Ổ bánh | Độ dày | Ở đâu |
|---|---|---|
| phân phối đều | $\dfrac1{b-a}$ | từ $a$ đến $b$, chỗ nào cũng như nhau |
| hình của Alice | $\tfrac32-6x^2$ | từ $-\tfrac12$ đến $\tfrac12$ |
| phân phối mũ | $\lambda e^{-\lambda x}$ | từ 0 trở đi, không có điểm cuối |

Chẳng hạn tàu muối có thể vào bến lúc nào cũng được từ 3 giờ 10 đến 5 giờ 10, mọi thời điểm như nhau. Ổ bánh của tàu này dài hai giờ, nên chỗ nào mứt cũng dày $\tfrac12$ tính cho một giờ. Ổ bánh cuối cùng thì dài vô tận, vậy mà một hũ mứt vẫn đủ, vì mứt mỏng đi rất nhanh. Số $\lambda>0$ cho biết ở đầu bánh mứt dày bao nhiêu. Tính đến $x$ thì đã dùng $1-e^{-\lambda x}$ hũ mứt, và độ dốc của hàm này là $\lambda e^{-\lambda x}$. Ổ bánh ấy thuộc về chương 6.

## Những gì không phết ra được

Giờ quay lại tàu dầu đèn, nơi câu hỏi bắt đầu. Cứ bốn buổi chiều thì ba buổi tàu vào sau 4 giờ 10, và mọi thời điểm trong ba giờ kế tiếp đều như nhau. Vậy ba phần tư hũ mứt được phết đều ra ba giờ, mỗi giờ $\tfrac14$. Xác suất của các chuyến tàu muộn nằm ở đó, và vì thế không danh sách thời điểm nào bắt được chúng.

Nhưng còn một buổi trong bốn buổi, tàu vào đúng 4 giờ 10. Ở đó một phần tư hũ mứt nằm trên một mẩu vụn không có bề rộng. Không độ dày nào làm được việc ấy, vì dù dày đến đâu thì một thời điểm đơn lẻ vẫn chỉ có xác suất 0. Vậy tàu dầu đèn không có hàm mật độ, và chuyến đò trưa với các cột của mình cũng không.

![Hình 6. Tàu dầu đèn: một cục mứt bằng một phần tư hũ tại 4 giờ 10, phía sau là một lớp mỏng phết đều.](figs/06-vi.svg)

Nếu không có cục nào thì có phải lúc nào cũng có hàm mật độ không? Ai cũng muốn tin như vậy. Năm 1884, Georg Cantor mô tả một đường cong phá hỏng niềm tin ấy. Đường này đi từ 0 lên 1 mà không nhảy lần nào. Trên phần ba chính giữa, đường cong nằm ngang. Còn lại hai khúc, và phần ba chính giữa của mỗi khúc lại là một đoạn nằm ngang, cứ thế mãi không dừng. Các đoạn nằm ngang dài tổng cộng $\tfrac13+\tfrac29+\tfrac4{27}+\cdots$, và sau $n$ lượt chỉ còn $(\tfrac23)^n$ quãng đường. Vậy toàn bộ việc leo từ 0 lên 1 diễn ra trên một tập hợp có độ dài 0. Muốn có độ dày trên đó thì lại phải phết mứt lên một thứ không có bề rộng. Sách toán làm rõ điều này trong bài tập của mục 3.5, còn các chi tiết thì ta tạm tin.

![Hình 7. Đường cong của Cantor. Đường này không có bước nhảy và gần như chỗ nào cũng nằm ngang. Đường cong này không ứng với hàm mật độ nào.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ các đống tới độ dày, rồi trở lại xác suất.](figs/08-vi.svg)

Oliver đem bức thư có đóng dấu lồng vào khung. Và vì giờ đã biết cách làm việc với các văn phòng, cậu nhận luôn chuyện tàu muối, con tàu phải nộp phí cho cảng theo độ trễ. Phí bằng bình phương của độ trễ. Độ trễ nào cũng như nhau. Vậy thì phí nào cũng phải như nhau chứ?

## Bí mật toán học

> Biến ngẫu nhiên $X$ có **hàm mật độ** $f$ nếu $f(x)\ge0$ với mọi $x$ và hàm phân phối của $X$ là
>
> $$F(x)=\int_{-\infty}^x f(t)\,dt\qquad\text{với mỗi }x.$$
>
> Khi đó:
>
> $$\begin{gathered}\int_{-\infty}^{\infty}f(t)\,dt=1,\\ \mathbb P(a<X\le b)=\int_a^b f(t)\,dt,\\ \mathbb P(X=x)=0,\\ F'(x)=f(x)\ \text{ tại nơi } f \text{ liên tục.}\end{gathered}$$
>
> Nếu $f$ liên tục tại $x$ và độ dài $h$ nhỏ thì xác suất $\mathbb P(x<X\le x+h)$ gần bằng $f(x)\cdot h$. Giá trị $f(x)$ không phải là xác suất. Đó là xác suất tính cho một đơn vị của $x$, và có thể lớn hơn 1.

Cách đọc các kí hiệu: $\int_a^bf(t)\,dt$ là diện tích dưới đường cong $f$ từ $a$ đến $b$. Khi phía dưới ghi $-\infty$, ta bắt đầu từ chỗ càng lúc càng xa về bên trái, và diện tích tiến tới một số cố định, gần bao nhiêu cũng được. $F'(x)$ là độ dốc của $F$ tại $x$. "Liên tục" nghĩa là tại chỗ ấy đường cong $f$ không nhảy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh cần nhớ | Dùng để làm gì |
|---|---|---|
| Hàm mật độ | Mứt trên ổ bánh dài một giờ | Mô tả một con số có thể nằm bất kì đâu trong một khoảng |
| Xác suất là diện tích | Khúc bánh từ 4 giờ 10 đến 4 giờ 25 | Tính xác suất của một khoảng |
| Một thời điểm đơn lẻ | Mẩu vụn không có bề rộng | Thấy xác suất ở đó bằng 0 |
| Độ dày | Những khúc bánh ngắn dần | Đọc $f(x)$ là xác suất tính cho một giờ |
| Đơn vị | Bức thư có đóng dấu | Không sợ một con số lớn hơn 1 |
| Độ dốc của $F$ | Hai đường cong của tàu thư | Đi từ đường này sang đường kia |
| Không có mật độ | Cục mứt của tàu dầu đèn | Trước hết xem có giá trị nào đứng một mình mà vẫn có xác suất không |

## Thử nghĩ xem

1. Một con tàu có thể vào bến lúc nào cũng được trong hai mươi phút sau 12 giờ trưa, mọi thời điểm như nhau. Tính cho một giờ thì xác suất dày bao nhiêu? Tính cho một phút thì bao nhiêu?
2. Một mũi phi tiêu cắm vào tấm bia tròn bán kính 1, những phần có diện tích bằng nhau thì có xác suất bằng nhau. Gọi $R$ là khoảng cách tới tâm. Hãy tìm $F(r)$ và hàm mật độ. Vì sao ở tâm mật độ bằng 0, trong khi cắm trúng tâm thì ai cũng thích?
3. Cậu bé vẽ một hàm mật độ cao 1 từ 4 giờ 10 đến 5 giờ 40, còn ở chỗ khác thì bằng 0, đơn vị là giờ. Sai ở đâu, và sửa thế nào?

::: {.answers}
**Lời giải.** 1. Ổ bánh dài $\tfrac13$ giờ, nên độ dày là 3 tính cho một giờ và $\tfrac1{20}$ tính cho một phút. 2. Không quá $r$ nghĩa là rơi vào hình tròn nhỏ, chiếm $r^2$ diện tích tấm bia. Vậy $F(r)=r^2$, và hàm mật độ là độ dốc $2r$, với $r$ từ 0 đến 1. Những chỗ gần tâm không hề kém chỗ khác, chỉ là có ít chỗ như thế: vành tròn bán kính nhỏ thì diện tích nhỏ. 3. Một giờ rưỡi với độ cao 1 cho diện tích 1,5, mà diện tích phải bằng 1. Lấy độ cao $\tfrac23$ thì đúng.
:::

## Ghi chú lịch sử

**Đặt tên cho độ dày.** Các nhà toán học đã dùng những đường cong như thế từ lâu trước khi thống nhất được một cái tên. Trong cuốn sách về phép tính xác suất in năm 1912, A. A. Markov viết "Wahrscheinlichkeitsdichte", nghĩa là mật độ xác suất. Trong tiếng Anh, J. V. Uspensky năm 1937 nói một biến được phân phối với mật độ là một hàm nào đó, còn Harold Jeffreys dùng cụm từ "probability density" năm 1939. Tên dài hơn, "probability density function", có trong bản tiếng Anh năm 1946 của một cuốn sách của Harald Cramér. Các tên ấy đều mượn từ khối lượng riêng của một sợi dây hay một hòn đá, cũng là một lượng tính cho mỗi đơn vị chứ chưa phải là khối lượng.

*Nguồn: Jeff Miller, "Earliest Known Uses of Some of the Words of Mathematics (P)", MacTutor, University of St Andrews, đọc ngày 31 tháng 12 năm 2026.*
