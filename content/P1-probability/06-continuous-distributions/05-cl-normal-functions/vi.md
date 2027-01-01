---
title: Từ ngọn đồi mà ra
form: 2
quote: "Làm đổ trà thì không cấm. Chỉ đem bình phương lên."
by: "Ông thanh tra Sở Cân Đo, nói với một vũng trà nhỏ"
---

Ông thanh tra Sở Cân Đo uống trà đến giọt cuối cùng, rồi đem cái tách không lên cân. Xong xuôi ông mở sổ, đọc to điều lệ. Sai số được đếm bằng bước, với tách của quán này thì mỗi bước là 8 mililít. Lệch một bước phạt 1 xu, hai bước phạt 4 xu, ba bước phạt 9 xu, còn nửa bước thì phạt một phần tư xu. Rót thừa hay rót thiếu cũng như nhau.

Oliver thấy chẳng có gì phải lo. Bà chủ quán rót thừa cũng nhiều như rót thiếu, vậy sai số trung bình của bà bằng 0. Bình phương của 0 vẫn là 0, và bà không phải trả gì hết.

![Hình 1. Điều lệ trong cuốn sổ. Tiền phạt là bình phương của sai số.](figs/01-vi.svg)

## Bình phương một ngọn đồi

Ông thanh tra giải thích rằng xưa nay ông chưa trả lại tiền cho ai. Tách thiếu một bước không đem về một xu, mà cũng mất một xu như tách thừa một bước. Sai số thì bù trừ cho nhau được, bình phương của sai số thì không.

Chuyện 6.3 đã cho biết các sai số trông ra sao. Đếm bằng bước, sai số của một tách là một số $Z$ có phân phối chuẩn tắc, kỳ vọng 0 và độ lệch chuẩn 1. Tiền phạt là $Z^2$. Tiền phạt không quá 4 khi sai số không quá 2 bước, dù về bên trái hay bên phải, vậy các dải của ngọn đồi cho ta ngay các khoản phạt. (Dải nửa bước cũng được tính theo cách của các dải kia.)

| Phạt không quá, tính bằng xu | ¼ | 1 | 4 | 9 |
|---|---:|---:|---:|---:|
| Sai số không quá, tính bằng bước | ½ | 1 | 2 | 3 |
| Số tách trong 1000 | 383 | 683 | 954 | 997 |

Trung bình mỗi tách mất bao nhiêu? Trung bình của $Z^2$ chính là phương sai của $Z$, vì kỳ vọng của $Z$ là 0. Vậy là đúng 1 xu, và một nghìn tách thì mất chừng một nghìn xu. Khoản phạt nhỏ thì hay gặp, thỉnh thoảng mới có một khoản lớn: trong 1000 tách có 317 tách bị phạt nhiều hơn mức trung bình, và 46 tách bị phạt hơn bốn lần mức ấy.

Phân phối của tiền phạt có còn là một ngọn đồi không? Nó không có sườn bên trái, vì chẳng khoản phạt nào dưới 0. Còn ngay tại 0 thì có chuyện lạ. Khoản phạt rất nhỏ ứng với một dải hẹp ở giữa ngọn đồi, và chỗ ấy ngọn đồi cao chừng $0{,}4$.

| | đoạn đầu | đoạn sau |
|---|---:|---:|
| Phạt dưới, tính bằng xu | 0,01 | 0,0001 |
| Sai số dưới, tính bằng bước | 0,1 | 0,01 |
| Bề rộng của dải, cả hai phía của 0 | 0,2 | 0,02 |
| Xác suất: 0,4 nhân với bề rộng | 0,08 | 0,008 |
| Độ dày: xác suất chia cho mức phạt ở dòng đầu | 8 | 80 |

Càng gần 0, độ dày càng tăng, không có giới hạn nào. Công thức của mật độ là

$$f(x)=\frac1{\sqrt{2\pi x}}\,e^{-x/2}\qquad(x>0).$$

Chính $\sqrt x$ ở mẫu số gây ra điều đó. Đường cong muốn cao bao nhiêu cũng được, miễn là diện tích bằng 1.

![Hình 2. Bên trái là ngọn đồi của sai số, bên phải là đường cong của tiền phạt, đường này còn lên cao mãi ngoài hình. Hai phần cùng màu có diện tích bằng nhau.](figs/02-vi.svg)

Dáng này ta gặp rồi. Một lũy thừa của $x$ nhân với một hàm mũ giảm là phân phối gamma, và ở đây là $\mathrm{Gamma}(\frac12;\ \frac12)$, trường hợp nằm giữa các số nguyên mà ta để dành từ Chuyện 6.4. Khi dùng cho bình phương, phân phối này có tên thứ hai là **phân phối chi bình phương** với một bậc tự do, viết là $\chi^2(1)$. Số bậc tự do cho biết có bao nhiêu số độc lập được đem bình phương.

## Giọt trà cuối cùng

Rót xong mỗi tách, đầu vòi ấm còn đọng một giọt cuối. Trên khay có vẽ một bông hoa nhỏ, và bà chủ quán cho giọt trà rơi xuống đó. Giọt trà có thể lệch tâm bông hoa theo hai hướng, hướng ngang và hướng dọc. Ta giả định mỗi sai số là một số chuẩn tắc, đếm bằng bước dài một xentimét, và hai sai số độc lập với nhau. Ông thanh tra phạt cả hai:

$$Z_1^2+Z_2^2.$$

Theo định lý Pythagoras, đó là bình phương khoảng cách từ giọt trà đến tâm bông hoa.

Tổng này có phân phối gì? Xác suất của những việc độc lập thì nhân với nhau. Vậy ta nhân hai ngọn đồi, và các số mũ cộng lại:

$$\frac1{\sqrt{2\pi}}e^{-x^2/2}\cdot\frac1{\sqrt{2\pi}}e^{-y^2/2}=\frac1{2\pi}\,e^{-(x^2+y^2)/2}.$$

Vế phải chỉ còn lại khoảng cách. Các giọt trà chất thành một ụ tròn, hướng nào cũng cao như nhau.

Bây giờ hãy vẽ những vòng tròn quanh tâm, nhưng từ vòng này sang vòng kế tiếp, cho *bình phương* của khoảng cách tăng thêm cùng một lượng $d$. Hình tròn có bình phương bán kính là $s$ thì có diện tích $\pi s$. Vậy vành nào cũng có diện tích $\pi d$, vành hẹp ở ngoài cũng như vành rộng ở trong. Trên một vành mỏng, ụ trà cao gần như đều nhau, bằng $\frac1{2\pi}e^{-s/2}$. Diện tích nhân chiều cao là

$$\pi d\cdot\frac1{2\pi}\,e^{-s/2}=\frac12\,e^{-s/2}\,d.$$

Đó là phân phối của ngọn đèn, $\mathrm{Exp}(\frac12)$, kỳ vọng 2. Hai ngọn đồi bình phương lên rồi cộng lại thành một phân phối mũ. Giọt trà cách tâm hơn 2 bước nếu bình phương của khoảng cách lớn hơn 4, và xác suất của việc đó là $e^{-2}\approx0{,}135$. Nếu chỉ có một sai số thì trong 1000 lần chỉ 46 lần lệch quá 2 bước.

![Hình 3. Bốn trăm giọt trà quanh bông hoa (do máy tính tạo ra, số khởi đầu là 5). Các vành có diện tích bằng nhau. Những cột bên phải đếm số giọt trong từng vành. Năm giọt rơi ngoài vành cuối cùng, không vẽ ở đây.](figs/03-vi.svg)

Có nhiều bình phương hơn thì cứ thế mà làm. Tổng của $k$ bình phương độc lập có phân phối $\chi^2(k)$, tức phân phối chi bình phương với $k$ bậc tự do. Đó là $\mathrm{Gamma}(\frac k2;\ \frac12)$, kỳ vọng $k$ và phương sai $2k$. Khi $k$ chẵn, ta thấy ngay vì sao: các bình phương đi thành từng cặp, mỗi cặp là một lần đợi của ngọn đèn, và $\frac k2$ lần đợi độc lập nối nhau chính là phân phối gamma của Chuyện 6.4. Khi $k$ lẻ, ta tạm tin là vẫn đúng.

Phải có hai chữ "độc lập". Nếu ông thanh tra ghi tiền phạt của cùng một tách hai lần thì được $2Z^2$, kỳ vọng cũng là 2. Nhưng theo bảng đầu tiên, trong 1000 tách có 383 tách mà số này không quá nửa xu, còn tổng hai khoản phạt độc lập thì chỉ có xác suất $1-e^{-1/4}\approx0{,}221$ để không quá nửa xu.

::: {.verse}
**Cuốn sổ của ông thanh tra**

| Tách này vơi, tách kia đầy,
| Gộp chung thì đúng, sổ này vẫn ghi.
| Bình phương chẳng kể dấu gì,
| Vơi đầy cũng phạt, chẳng khi nào hòa.
| Khoản to nằm rải đằng xa,
| Khoản con con đứng sát nhà số không.
:::

## Chia sai số này cho sai số kia

Cuốn sổ còn một cột nữa. Ông thanh tra kẻ một đường thẳng từ tâm bông hoa đến giọt trà rồi ghi độ dốc của đường ấy. Độ dốc là quãng đi lên chia cho quãng đi ngang, ở đây là sai số dọc chia cho sai số ngang, $Z_2/Z_1$. Ông bảo ông ghi cột này đã nhiều năm, và ông chỉ cần biết trung bình của nó.

Con số này cũng từ hai ngọn đồi mà ra, và số lần dương cũng nhiều như số lần âm. Ai cũng chờ một ngọn đồi nữa. Nhưng ụ trà thì tròn, nên đường thẳng ngả về hướng nào cũng dễ như nhau. Hãy đo góc $\theta$ của nó so với phương ngang, từ $-90°$ đến $90°$. Ở góc $45°$, quãng đi lên bằng quãng đi ngang, và độ dốc là 1. Nói chung, độ dốc là $\tan\theta$. Độ dốc nằm giữa $-1$ và $1$ khi góc nằm giữa $-45°$ và $45°$, mà đó là một nửa số hướng. Các xác suất khác trong bảng dưới đây cũng là những phần của góc như vậy. Ở đây chỉ xét độ lớn, không xét dấu.

| Độ lớn vượt quá | 1 | 3 | 10 | 100 |
|---|---:|---:|---:|---:|
| Sai số chuẩn tắc, trong 1000 | 317 | 3 | 0 | 0 |
| Độ dốc của đường thẳng, trong 1000 | 500 | 205 | 63 | 6 |

![Hình 4. Một nửa số hướng có độ dốc từ −1 đến 1. Bên phải là đường cong của độ dốc, vẽ cạnh ngọn đồi.](figs/04-vi.svg)

Phân phối này là **phân phối Cauchy**, với mật độ $\frac1{\pi(1+x^2)}$. Nhìn từ xa, đường cong giống một ngọn đồi, nhưng hai đuôi hạ xuống chậm hơn nhiều.

Còn trung bình? Theo cái cân của Chương 4, ta nhân mỗi giá trị với xác suất của nó. Trong bảng, cứ 1000 đường thì 63 đường dốc hơn 10 và chỉ 6 đường dốc hơn 100. Cứ thế tiếp tục: giá trị lớn hơn mười lần thì hiếm hơn chừng mười lần. Vậy các đoạn từ 10 đến 100, từ 100 đến 1000, rồi cứ thế, đoạn nào cũng góp một sức nặng gần như nhau. (Tính bằng tích phân thì mỗi đoạn góp chừng $0{,}73$.) Những đoạn ấy không bao giờ hết. Đĩa cân bên phải nặng vô hạn, đĩa bên trái cũng vậy. Số 0 nằm giữa, nhưng không phải là kỳ vọng. Vì nếu lúc nào cũng đếm sang phải xa gấp mười lần sang trái thì dù đi xa đến đâu, bên phải vẫn nặng hơn $0{,}73$. Đếm cách khác thì ra đáp số khác. Vậy phân phối này không có kỳ vọng.

Có thể thấy điều đó ngay trong sổ. Máy tính cho 100 000 giọt trà rơi, số khởi đầu là 54, và dọc đường ghi lại hai trung bình. Hàng đầu là trung bình của sai số dọc, để so sánh.

| Số giọt đã rơi | 10 | 100 | 1000 | 10 000 | 100 000 |
|---|---:|---:|---:|---:|---:|
| Trung bình của sai số dọc | −0,01 | 0,08 | −0,03 | −0,01 | 0,00 |
| Trung bình của độ dốc | −0,22 | 0,67 | −1,45 | 0,39 | 2,45 |

Sai số thì lắng xuống, độ dốc thì không. Giọt thứ 61 470 rơi gần như đúng phía trước hoặc đúng phía sau bông hoa, độ dốc là 133 544, và một mình giọt ấy kéo trung bình của mọi giọt từ 1,77 lên 3,94. Số khởi đầu khác thì cho những cú nhảy khác. Có một điều ta tạm tin: trung bình của một trăm độ dốc có phân phối y hệt như một độ dốc. Ông thanh tra đã ghi cột ấy nhiều năm, và vẫn chỉ biết bằng buổi đầu tiên.

Ông có thể hỏi trung vị. Trung vị là 0, và một nửa số đường có độ dốc từ −1 đến 1. Hai con số này thì có, và đủ để tả phân phối.

![Hình 5. Hai trung bình qua 100 000 giọt trà. Đường xanh lắng về 0. Đường cam nhảy vọt, lên hoặc xuống, mỗi khi gặp một đường thẳng dốc đứng. Trên trục dưới, từ vạch này sang vạch kế tiếp, số giọt tăng gấp mười.](figs/05-vi.svg)

## Cái búa và tảng đường phèn

Món cuối cùng trên khay là đường phèn. Đường phèn chở về thị trấn còn nguyên từng tảng lớn, và phải có người lấy búa đập ra. Sau mỗi nhát búa, viên đường chỉ còn một phần. Nhát đầu để lại một nửa, nhát sau để lại một phần ba, vậy là còn một phần sáu: các phần ấy nhân với nhau. Lôgarit biến tích thành tổng, và Chương 11 sẽ nói vì sao nhiều chuyện tình cờ nhỏ cộng lại thì thành ngọn đồi. Vậy ta hãy giả định lôgarit của khối lượng theo ngọn đồi, và một viên đường nặng $e^Z$ gam.

| Số $Z$ | −2 | −1 | 0 | 1 | 2 |
|---|---:|---:|---:|---:|---:|
| Khối lượng $e^Z$, tính bằng gam | 0,14 | 0,37 | 1 | 2,72 | 7,39 |

Một nửa số viên có $Z$ dưới 0, nên một nửa nhẹ hơn 1 gam. Đó là trung vị. Nhưng tiến một bước thì thêm $1{,}72$ gam, lùi một bước chỉ bớt $0{,}63$ gam. Vì thế kỳ vọng cao hơn, bằng $e^{1/2}\approx1{,}65$ gam, và trong 1000 viên chỉ có 309 viên nặng hơn kỳ vọng. Ai nhặt được viên nặng đúng mức trung bình là đã hơn phần đông người khác. Đó là **phân phối loga-chuẩn**: lôgarit của con số có phân phối chuẩn.

![Hình 6. Khối lượng của các viên đường. Trung vị ở 1 gam, còn vài viên nặng, vẽ thành những chiếc hộp, kéo kỳ vọng lên 1,65.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Một ngọn đồi, và những gì từ đó mà ra.](figs/07-vi.svg)

::: {.verse}
**Đường dốc nhất**

| Chín mươi chín đường thoải,
| Trung bình nhỏ và hiền.
| Thêm một đường dựng đứng,
| Bỗng tất cả đảo điên.
|
| Xếp lại theo lớn nhỏ,
| Hỏi đường đứng giữa hàng.
| Có đường cao chạm gió,
| Đường giữa vẫn nằm ngang.
:::

Với một nghìn tách, bà chủ quán nợ chừng một nghìn xu. Bà trả bằng trà. Vì trà ấy cũng rót bằng mắt nên khoản trả có sai số, và ông thanh tra lại ghi vào sổ.

Rồi ông lật thêm một trang trong danh sách của bà, và ở đó không có tách trà nào. Trang ấy ghi một nghìn người khách, mỗi người ngồi lại bao nhiêu phút. Những con số này thì hợp với đường cong nào?

## Bí mật toán học

> Cho $Z,Z_1,Z_2,\dots$ là các số chuẩn tắc độc lập.
>
> **Chi bình phương:** $Z_1^2+\dots+Z_k^2$ có phân phối $\chi^2(k)=\mathrm{Gamma}(\frac k2;\ \frac12)$, kỳ vọng $k$ và phương sai $2k$. Khi $k=2$, đó là $\mathrm{Exp}(\frac12)$.
>
> **Cauchy:** $Z_2/Z_1$ có mật độ $\frac1{\pi(1+x^2)}$. Trung vị là 0, và không có kỳ vọng.
>
> **Loga-chuẩn:** $e^{\mu+\sigma Z}$ có trung vị $e^\mu$ và kỳ vọng $e^{\mu+\sigma^2/2}$.

Kỳ vọng của $e^Z$ tìm được nhờ dời ngọn đồi. Trong $e^z\cdot e^{-z^2/2}$, số mũ là $z-\frac{z^2}2=\frac12-\frac{(z-1)^2}2$. Vậy ta có $e^{1/2}$ nhân với một ngọn đồi đứng ở 1, mà diện tích của ngọn đồi ấy là 1. Công thức cho tiền phạt thì tìm được nhờ độ dài: một đoạn phạt ngắn $d$ gần $x$ ứng với hai đoạn sai số, một gần $\sqrt x$, một gần $-\sqrt x$, mỗi đoạn dài $\frac d{2\sqrt x}$. Công thức này còn cho ta một món quà, vì diện tích chỉ bằng 1 khi $\Gamma(\frac12)=\sqrt\pi$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chi bình phương, một bình phương | Tiền phạt cho một tách | Những sai số không được bù trừ |
| Hai bình phương | Các vành cùng diện tích quanh bông hoa | Bình phương khoảng cách theo phân phối của ngọn đèn |
| $k$ bình phương | Một dãy tách, tách nào cũng bị phạt | Cộng các sai số bình phương |
| Phân phối Cauchy | Đường đến giọt trà dốc bao nhiêu? | Lời nhắc: có phân phối không có kỳ vọng |
| Trung vị thay cho kỳ vọng | Đường đứng giữa hàng | Tả một phân phối mà trung bình không lắng xuống |
| Phân phối loga-chuẩn | Đường phèn dưới nhát búa | Những kích cỡ sinh ra do phép nhân |

## Thử nghĩ xem

1. Bà chủ quán rót bốn tách, các sai số độc lập với nhau. Kỳ vọng và phương sai của tổng tiền phạt là bao nhiêu?
2. Xác suất để giọt trà cuối cùng cách tâm bông hoa hơn một bước là bao nhiêu?
3. Một hôm khác, sai số nào cũng cao thêm một bước: thay cho $Z$ là $Z+1$. Bây giờ tiền phạt trung bình là bao nhiêu?

::: {.answers}
**Lời giải.** 1. Phân phối là $\chi^2(4)$, nên kỳ vọng là 4 xu và phương sai là 8. 2. Bình phương khoảng cách phải lớn hơn 1. Xác suất là $e^{-1/2}\approx0{,}61$. 3. $(Z+1)^2=Z^2+2Z+1$. Các kỳ vọng là 1, 0 và 1, cộng lại là 2 xu. Xu thứ hai là do độ dời. Phân phối này không phải là chi bình phương, vì sai số không còn kỳ vọng 0 nữa.
:::

## Ghi chú lịch sử

**Người sinh viên trong nhà máy bia.** William Gosset là nhà hóa học, từ năm 1899 ông làm việc ở nhà máy bia Guinness tại Dublin. Ở đó ông cần đến thống kê cho những mẫu nhỏ. Ông công bố bài viết dưới bút danh "Student", nghĩa là sinh viên, và phân phối t của Student, bà con với các phân phối trong chuyện này, đến nay vẫn mang tên ấy. Ông tìm ra phân phối đó một phần nhờ tính toán, một phần nhờ các số ngẫu nhiên.

*Nguồn: J. J. O'Connor và E. F. Robertson, "William Sealy Gosset", MacTutor History of Mathematics.*

**Phân phối mang tên người đến sau.** Siméon Denis Poisson đã viết về phân phối Cauchy năm 1824, rất lâu trước khi Augustin Louis Cauchy dùng đến nó năm 1853. Bản thân đường cong còn lâu đời hơn. Maria Agnesi mô tả nó năm 1748, và trước bà đã có Pierre de Fermat và Guido Grandi nghiên cứu.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (C)", và "Witch of Agnesi", MacTutor History of Mathematics.*
