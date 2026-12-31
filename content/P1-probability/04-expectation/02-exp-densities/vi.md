---
title: Thanh cân không kẽ hở
form: 2
quote: "Tôi đặt một tấm ván biết giữ thăng bằng. Họ gửi đến một tấm ván và một tờ hóa đơn, và chỉ tờ hóa đơn là cân đối."
by: "Ông Edmund, thư gửi bác thợ mộc"
---

Hãng phà chỉ có một nguyện vọng giản dị. Phà trễ bao nhiêu phút thì họ muốn được trả bấy nhiêu xu, tiền trả sau chuyến đi, còn giá thì phải biết trước chuyến đi. Thế là ông Edmund phải treo độ trễ lên thanh đồng của mình, và rắc rối bắt đầu từ đó. Ông cầm cái móc của vạch 10 phút. Nhưng có bao giờ phà trễ tròn 10 phút đâu. Nó trễ 9 phút và một tí, hoặc 10 phút và một tí, mà mỗi lần cái "một tí" ấy lại một khác.

Độ trễ có thể là bất cứ số nào từ 0 đến 60, và không số riêng lẻ nào có trọng lượng. Xác suất để phà trễ đúng 10 phút, đúng đến từng phần nghìn tỉ của giây, là 0. Cứ treo từng quả cân như thế thì thanh đồng trống trơn đến muôn đời.

## Một cái nêm bằng gỗ

Thứ ông Edmund có trong tay là nhật ký của 36 chuyến phà, chia theo từng mười phút:

| Độ trễ (phút) | 0 đến 10 | 10 đến 20 | 20 đến 30 | 30 đến 40 | 40 đến 50 | 50 đến 60 |
|---|---:|---:|---:|---:|---:|---:|
| Số chuyến | 11 | 9 | 7 | 5 | 3 | 1 |

Số sau kém số trước đúng 2, nên ta chọn một mô hình đơn giản. Xác suất có một **độ dày**, dày nhất ở 0 rồi giảm theo một đường thẳng, đến 60 thì hết. Ở phút thứ $x$, độ dày là $\frac{60-x}{1800}$. Số $1800$ có mặt ở đó để tất cả cộng lại bằng 1: tam giác dài $60$, cao $\frac{60}{1800}=\frac1{30}$ có diện tích đúng bằng 1. Độ dày không phải là xác suất. Xác suất là diện tích: phà trễ từ 0 đến 10 phút với xác suất $\frac{11}{36}$, bằng diện tích của mảnh đầu tiên, khớp với nhật ký.

Bác thợ mộc đẽo cho ông một cái mẫu bằng gỗ dài bằng cánh tay, một đầu dày, đầu kia mỏng dần thành một cạnh sắc. Vật như thế gọi là cái nêm. Bây giờ chẳng còn quả cân nào treo trên móc. Chính gỗ là trọng lượng, và chỗ nào cũng có một ít.

![Hình 1. Các cột của nhật ký và cái nêm thay cho chúng. Diện tích trên mỗi đoạn là xác suất độ trễ rơi vào đoạn ấy.](figs/01-vi.svg)

Phải đặt ngón tay ở đâu? Oliver bảo ở 30, vì cái nêm chạy từ 0 đến 60. Nó đổ ngay về đầu dày, trúng vò mực, vì ba phần tư số gỗ nằm bên trái vạch 30. Cậu bèn nghĩ ra một cách khôn hơn. Cậu tìm cái vạch chia đôi số gỗ, mỗi bên một nửa, ở khoảng $17{,}6$ phút, rồi đặt ngón tay vào đó. Cái nêm lại đổ, lần này về phía đầu mỏng.

Ai cũng ngạc nhiên. Hai nửa nặng bằng nhau mà vẫn không thăng bằng! Nhưng hai nửa ấy không ở cách ngón tay như nhau. Nửa trái thì ngắn và nằm sát ngón tay. Nửa phải thì dài, những mẩu cuối nằm tít ngoài xa. Ngón tay không chỉ hỏi có bao nhiêu gỗ. Nó hỏi bao nhiêu gỗ, nhân với cách bao xa.

![Hình 2. Ba chỗ đặt ngón tay. Chỉ ở vạch 20 cái nêm mới nằm ngang.](figs/02-vi.svg)

## Cưa thành từng lát

Ở 4.1 ta đã biết cách làm: giá trị nhân trọng lượng, rồi cộng lại. Vậy là Alice cưa. Cô bé cưa cái nêm ở mỗi vạch mười phút và được sáu lát, nặng $\frac{11}{36},\frac9{36},\frac7{36},\frac5{36},\frac3{36},\frac1{36}$. Rồi cô treo mỗi lát vào một cái móc ở mép trái của nó, tức là ở 0, 10, 20, và tiếp tục như thế. Làm vậy nghĩa là cô bớt mọi độ trễ xuống số tròn chục. Bây giờ thanh đồng lại có móc, và cô tính như cũ:

$$\frac{0\cdot11+10\cdot9+20\cdot7+30\cdot5+40\cdot3+50\cdot1}{36}=\frac{550}{36}\approx15{,}28$$

Giá này quá thấp, vì cô đã rút ngắn mọi độ trễ. Nhưng không độ trễ nào bị rút quá 10 phút, nên giá đúng chỉ có thể cao hơn nhiều nhất 10 xu. Muốn tốt hơn thì cưa mỏng hơn. Bảng dưới đây cho biết kết quả với những lát ngày càng mỏng. Các tổng được tính theo đúng cách trên, bằng một cái máy không biết mệt.

| Bề rộng một lát | Giá khi làm tròn xuống | Thấp hơn giá đúng nhiều nhất |
|---|---:|---:|
| 10 phút | 15,28 | 10 |
| 5 phút | 17,57 | 5 |
| 1 phút | 19,50 | 1 |
| 6 giây | 19,95 | 0,1 |

![Hình 3. Những lát mười phút và năm phút. Mỗi lát treo ở mép trái của nó, nên lát càng mỏng thì thanh đồng càng giống cái nêm.](figs/03-vi.svg)

Giá cứ tăng dần, và khoảng trống còn lại cho giá đúng thu nhỏ dần về 0. Chỉ có một số nằm vừa trong khoảng trống của mọi hàng, dù lát có mỏng đến đâu. Đó là 20, ở một phần ba quãng từ đầu dày sang đầu mỏng. (Bạn cứ lấy một miếng phô mai hình nêm mà thử.)

Hãy nhìn một lát mỏng ở vạch $x$. Trọng lượng của nó là độ dày nhân bề rộng. Sức kéo của nó là $x$ nhân độ dày nhân bề rộng. Cả cái nêm là tổng của mọi sức kéo ấy, khi các lát mỏng dần, mỏng mãi. Một tổng như vậy gọi là **tích phân**. Nó là một diện tích ghép từ những tấm ván mỏng, và tập N1 kể cách tìm ra nó mà không cần cưa. Nếu $f(x)$ là độ dày ở $x$, ta viết

$$\mathbb{E}[X]=\int_{-\infty}^{\infty}x\,f(x)\,dx$$

Dấu $\int$ là chữ S kéo dài, chữ đầu của "summa", tiếng Latinh nghĩa là tổng. Ký hiệu $dx$ là bề rộng của một lát. Hai đầu nói rằng ta đi hết cả đường thẳng, còn chỗ nào không có gỗ thì $f$ bằng 0 và chẳng góp gì. Với cái nêm, $\int_0^{60}x\cdot\frac{60-x}{1800}\,dx=20$. Hãng phà trả 20 xu, và quy tắc của thanh đồng vẫn còn nguyên: giá trị nhân trọng lượng, cộng tất cả lại.

::: {.verse}
**Cái nêm**

| Cái nêm đầu nhỏ đầu to,
| Kê vào chính giữa, đổ vò mực đen.
| Chia đôi gỗ, lại kê lên,
| Lần này đầu nhọn chúi liền xuống sân.
| Mạt cưa cũng có phần cân,
| Nằm xa thì sức kéo dần lớn thêm.
| Một phần ba, đặt tay êm:
| Cái nêm nằm thẳng, im lìm không nghiêng.
:::

## Ba chỗ không giống nhau

Vậy một tấm ván có ba chỗ đáng để ý: chỗ dày nhất, chỗ chia đôi số gỗ, và chỗ giữ thăng bằng. Khi nói "thường thì", người ta hay lẫn chỗ nọ với chỗ kia. Với cái nêm, ba chỗ ấy là 0; $17{,}6$ và 20.

![Hình 4. Tấm ván phẳng, cái nêm, và tấm ván có đuôi dài. Ngón tay chỉ trung bình, đường gạch đứt chia số gỗ thành hai nửa bằng nhau.](figs/04-vi.svg)

Nếu tấm ván dày như nhau từ 0 đến 60 thì chỗ chia đôi và chỗ thăng bằng cùng ở chính giữa, ở vạch 30. Tấm ván thứ ba là của bưu điện. Một lá thư có thể đi bao nhiêu ngày cũng được, và cứ sau $6{,}9$ ngày thì độ dày còn một nửa, mà không bao giờ về hẳn 0. Sau $6{,}9$ ngày, một nửa số thư đã đến nơi. Nhưng trung bình lại là 10 ngày, vì có vài lá lang thang cả tháng. (Tấm ván này gọi là phân phối **mũ**, và N1 có công cụ để tính tích phân của nó.) Nếu ông trưởng bưu cục nói "một nửa số thư của chúng tôi đi chưa đến một tuần", còn ông Edmund nói "trung bình tôi phải chờ mười ngày", thì cả hai đều nói thật mà vẫn cãi nhau được.

## Ngọn đèn và bức tường dài

Vị khách cuối cùng trong ngày là ông trưởng bến cảng. Trên bến có một ngọn đèn xoay, trước mặt nó là một bức tường thẳng chạy dọc bờ biển về cả hai phía, dài đến mức chưa ai đi hết. Đèn cách tường một trăm bước. Tối đến, có người đẩy cho đèn quay. Nó dừng ở một hướng bất kỳ, mọi hướng về phía tường đều như nhau, và rọi một đốm sáng lên tường. Ông trưởng bến muốn một hợp đồng về đốm sáng ấy: cứ mỗi trăm bước về bên phải điểm giữa thì văn phòng trả ông 1 xu, cứ mỗi trăm bước về bên trái thì ông trả văn phòng 1 xu.

"Cái này thì miễn phí," Oliver nói. "Trái phải như nhau. Nó phải thăng bằng ở số 0."

Nghe rất có lý. Bác thợ mộc bắt tay làm tấm ván, dày ở giữa, mỏng dần về hai bên. Nhưng khi đèn gần như chiếu dọc theo tường thì đốm sáng văng ra rất xa, nên tấm ván không có đầu nào là đầu cuối. Bốn giờ chiều, nó thò ra ngoài cửa sổ. Năm rưỡi, nó chạm đến bưu điện và làm đổ một chồng thư hỏa tốc. Ông Edmund không gửi lời xin lỗi.

![Hình 5. Ngọn đèn và bức tường nhìn từ trên xuống. Góc tăng những bước bằng nhau thì trên tường là những bước ngày càng dài.](figs/05-vi.svg)

Trong lúc ấy, Alice hỏi riêng sức kéo của nửa bên phải. Ta đo bằng đơn vị một trăm bước. Khi đó độ dày ở $x$ là $\frac1{\pi(1+x^2)}$, một kết quả về các góc mà ta mượn của cuốn cẩm nang. Có nó, máy cộng được các lát từ 0 đến một vạch nào đó:

| Nửa phải, tính đến vạch | 10 | 100 | 1000 | 10 000 |
|---|---:|---:|---:|---:|
| Sức kéo | 0,73 | 1,47 | 2,20 | 2,93 |

Mỗi chặng mới dài gấp mười chặng trước và lại góp thêm chừng ấy, khoảng $0{,}73$. Lý do nằm ở độ dày. Xa gấp mười thì gỗ mỏng đi khoảng một trăm lần. Nhưng chặng ấy rộng gấp mười, gỗ trên đó lại cách ngón tay xa gấp mười, thế là bù lại vừa đủ. Có vô số chặng như vậy, nên sức kéo của nửa phải lớn hơn mọi con số. Nửa trái cũng thế.

Và bây giờ số 0 của Oliver không đứng vững nữa. Cưa tấm ván vô tận ở hai chỗ cách đều điểm giữa thì phần còn lại thăng bằng ở 0. Nhưng nếu bên phải cưa xa gấp đôi bên trái thì tổng các sức kéo là khoảng $0{,}22$, dù cưa xa đến đâu. Xa gấp mười thì được $0{,}73$. Đốm sáng vẫn là đốm sáng ấy, chỉ có chỗ cưa đổi. Một con số còn tùy người ta cưa ở đâu thì không phải là con số của ngọn đèn. Vậy tấm ván này **không có trung bình**, dù hai bên trông giống hệt nhau.

![Hình 6. Máy chọn ngẫu nhiên 10 000 độ trễ và 10 000 góc (số khởi đầu là 7), sau mỗi lần chọn lại tính trung bình. Trung bình của độ trễ ổn định dần ở gần 20. Trung bình của đốm sáng vẫn nhảy mỗi khi có một đốm văng ra xa. Đây là hình minh họa, không chứng minh điều gì.](figs/06-vi.svg)

Vì thế mà điều kiện ở 4.1 trở lại. Hãy đổi mọi sức kéo thành số dương rồi cộng trên cả đường thẳng. Chỉ khi tổng ấy hữu hạn, tấm ván mới có trung bình. Ông trưởng bến không mua được hợp đồng. Ông được mời một chén trà, còn bác thợ mộc nhận lại tấm ván, hay đúng hơn là phần mà bưu điện chịu trả.

## Con đường đã đi

![Hình 7. Đường đi từ nhật ký đến cái giá.](figs/07-vi.svg)

Vậy là ông Edmund có hai cách. Thứ gì đếm được thì dùng thanh đồng có móc, thứ gì trôi liền một mạch thì dùng tấm ván. Ông ghi mỗi cách vào một tấm thẻ.

Sáng hôm sau, một bác thợ làm đèn bước vào. "Đèn của tôi có dầu đủ cho mười giờ," bác nói. "Có cái không chịu cháy. Nó sáng đúng 0 giờ. Có cái tắt vào một lúc bất kỳ. Lại có cái cháy đến cùng, đúng 10 giờ. Vậy trung bình một cái đèn của tôi sáng được bao lâu?" Ông Edmund nhìn tấm thẻ thứ nhất, nhìn tấm thẻ thứ hai, rồi lật xem mặt sau của cả hai. Biết làm thế nào với một con số vừa thuộc loại này, vừa thuộc loại kia?

## Bí mật toán học

> Cho biến ngẫu nhiên $X$, tức một con số phụ thuộc vào ngẫu nhiên, có hàm mật độ (độ dày) $f$. Nghĩa là $\mathbb{P}(a\le X\le b)$ bằng diện tích dưới $f$ từ $a$ đến $b$.
>
> **Trung bình:** nếu $\displaystyle\int_{-\infty}^{\infty}\lvert x\rvert\,f(x)\,dx$ hữu hạn thì $\displaystyle\mathbb{E}[X]=\int_{-\infty}^{\infty}x\,f(x)\,dx$. Nếu không hữu hạn thì $X$ không có trung bình. Khi đó, riêng với $X\ge0$, ta viết $\mathbb{E}[X]=\infty$.
>
> **Phân phối đều từ $a$ đến $b$:** độ dày là $\dfrac1{b-a}$, trung bình là $\dfrac{a+b}2$.
>
> **Phân phối mũ, $\lambda>0$:** độ dày là $\lambda e^{-\lambda x}$ với $x\ge0$, trung bình là $\dfrac1\lambda$.
>
> **Ngọn đèn (phân phối Cauchy):** độ dày là $\dfrac1{\pi(1+x^2)}$, không có trung bình.

Chữ $\lambda$, đọc là "lam-đa", là một tốc độ. Thư của bưu điện có $\lambda=\frac1{10}$ cho mỗi ngày, nên trung bình là 10 ngày. Số $e\approx2{,}718$ là cơ số của sự tăng trưởng tự nhiên, bạn đã gặp ở N1.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Trung bình của một độ dày | Một ngón tay dưới cái nêm | Tìm giá công bằng cho thời gian, độ dài |
| Các lát | Lưỡi cưa cắt ngày càng mỏng | Thấy rằng tích phân vẫn là tổng quen thuộc |
| Chỗ chia đôi và chỗ thăng bằng | Cái nêm đổ về đầu mỏng | Không lẫn "một nửa số lần" với "trung bình" |
| Không có trung bình | Tấm ván đi sang bưu điện | Thử sức kéo từng bên trước khi tin vào sự đối xứng |

## Thử nghĩ xem

1. Quay ngược cái nêm lại, để đầu mỏng ở 0 và đầu dày ở 60. Nó thăng bằng ở đâu? Vì sao không cần tính?
2. Vì sao Alice treo mỗi lát ở mép trái? Nếu cô treo tất cả ở mép phải thì sao?
3. Một tấm ván bắt đầu ở 1, có độ dày $\frac1{x^2}$ với mọi $x\ge1$. Diện tích của nó là 1. Nó có trung bình không?

::: {.answers}
**Lời giải.** 1. Ở 40. Vẫn là cái nêm ấy nhìn trong gương, nên ngón tay ở một phần ba quãng tính từ đầu dày, tức là cách 60 đúng 20. 2. Treo ở mép trái thì giá nào cũng quá thấp, treo ở mép phải thì giá nào cũng quá cao, nhưng lệch không quá bề rộng một lát. Giá đúng kẹp ở giữa. Cả hai cách đều dẫn đến 20. 3. Không có trung bình hữu hạn. Sức kéo của một lát là $x\cdot\frac1{x^2}=\frac1x$ nhân với bề rộng. Từ 1 đến 10, từ 10 đến 100 và cứ thế, mỗi chặng góp thêm chừng ấy như nhau, giống ngọn đèn. Vậy trung bình là vô cực.
:::

## Ghi chú lịch sử

**Đường cong bị gọi nhầm tên.** Đường viền của tấm ván cho ngọn đèn đã có từ lâu. Guido Grandi nêu cách dựng nó năm 1703, và về sau gọi nó là *versiera*, từ một chữ Latinh chỉ sợi dây xoay cánh buồm. Maria Gaetana Agnesi dùng tên ấy trong cuốn giáo khoa tiếng Ý năm 1748. Người dịch sách sang tiếng Anh, John Colson, đọc nhầm thành *l'aversiera*, nghĩa là "mụ phù thủy", và từ đó trong tiếng Anh nó mang tên "phù thủy Agnesi". Năm 1824 Poisson dùng nó để nói về xác suất, năm 1853 Cauchy trở lại với nó. Ngày nay, phân phối của ngọn đèn, cái phân phối không có trung bình, mang tên Cauchy.

*Nguồn: MacTutor, Đại học St Andrews: "Maria Gaëtana Agnesi"; Earliest Known Uses of Some of the Words of Mathematics, các mục "Witch of Agnesi" và "Cauchy distribution".*
