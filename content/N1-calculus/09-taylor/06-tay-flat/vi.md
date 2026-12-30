---
title: Đường cong đánh lừa người sao chép
form: 2
quote: "Tối ấy tôi nhảy với tất cả mọi người. Muốn tránh cũng không được."
by: "Một quý bà, kể về đêm hội mùa gặt"
---

Tối nào cũng vậy, cứ đến mười giờ là mọi người nhảy đều dồn cả vào giữa sàn. Lúc đầu họ đứng dọc tường, đúng phép lịch sự, và không ai xô ai. Nhưng qua mỗi điệu van họ lại gần nhau thêm một chút, đến điệu cuối thì bốn mươi đôi đứng trong chỗ của sáu đôi. Ghế cũng theo vào, còn nước chanh thì đã ở đó từ chín giờ.

Ông chủ phòng khiêu vũ trách người sao chép. Mùa xuân ông có đặt bà vẽ lại mặt sàn, và bản vẽ treo ở lối vào: một nét thẳng, dài bốn mươi mét. Trên mẩu giấy ở cây đinh giữa bản vẽ cũ, độ cao bằng không, độ dốc bằng không, độ uốn bằng không, và mọi số sau đó cũng bằng không. Thế nên bản chép nào, dùng hai số hay hai mươi số, cũng vẫn là một nét nằm ngang. Chỉ có cái góc dành cho lời hứa thì bỏ trống, mà góc trống thì chẳng ai để ý.

Bây giờ bà đứng giữa phòng cùng Alice, Oliver và một cái thước thủy. Bà đã tính sai chăng?

## Thước thủy nói gì

Ở giữa phòng, sàn nằm ngang. Cách đó hai mét, sàn vẫn nằm ngang. Oliver đang cất thước vào hộp thì Alice đặt một thanh gỗ dài từ giữa phòng ra tường rồi cúi xuống nhìn bên dưới.

| Cách giữa phòng | Độ cao của sàn |
|---|---:|
| 2 m | 0,000 000 000 01 m |
| 3 m | 0,015 mm |
| 5 m | 18 mm |
| 10 m | 37 cm |
| 20 m, sát tường | 78 cm |

![Hình 1. Căn phòng từ tường này sang tường kia, độ cao vẽ lớn gấp mười lần. Nét đứt là bản chép. Ở giữa, mắt thường không tách được hai đường.](figs/01-vi.svg)

Ông chủ xuống hầm lấy bản vẽ cũ lên, hay đúng ra là phần mép mà lũ chuột còn chừa lại. Người thợ xây ngày trước đã ghi ở đó rằng cách giữa phòng một khoảng $x$ thì sàn cao bao nhiêu. Một đơn vị của $x$ là mười mét, còn độ cao tính bằng mét:

$$f(x)=e^{-\frac1{x^2}}\quad\text{với }x\ne0,\qquad f(0)=0.$$

Bên dưới có thêm một hàng chữ nhỏ: *Để họ gặp nhau mà không ai biết vì sao.*

## Các số không đều đúng

Oliver tin chắc người sao chép đã đọc nhầm mẩu giấy. Sàn lên cao tới $37$ centimét thì thế nào chẳng có một số khác không. Thế là họ xem lại từng số một.

Độ cao ở giữa là $0$. Độ dốc ở đó là chỗ mà "độ cao chia cho khoảng cách" dừng dần lại. Đây là câu hỏi dành cho hai cái sọt ở truyện trước: độ cao có nhỏ so với $x$ không? Còn so với $x^2$, so với $x^4$? Họ làm phép chia.

| Khoảng cách | $f(x)$ chia cho $x^2$ | chia cho $x^4$ | chia cho $x^{10}$ |
|---|---:|---:|---:|
| 5 m, $x=0{,}5$ | 0,07 | 0,29 | 19 |
| 3 m, $x=0{,}3$ | 0,0002 | 0,002 | 3 |
| 2 m, $x=0{,}2$ | 0,0000000003 | 0,000000009 | 0,0001 |

Ở đó lũy thừa mười đã nhỏ li ti, và cách giữa phòng năm mét, sàn còn cao gấp mười chín lần nó. Nhưng vào tới hai mét thì sàn cũng thấp hơn hẳn lũy thừa này. Lũy thừa nào sàn cũng thắng, lớn mấy cũng thế, và lý do nằm ở chiếc loa kèn. Chiếc loa $e^t$ là tổng của mọi mảnh của nó, mà với $t$ dương thì mảnh nào cũng dương. Vậy $e^t$ lớn hơn từng mảnh một, chẳng hạn lớn hơn $\frac{t^6}{720}$. Giờ ta đặt $t=\frac1{x^2}$ rồi lấy nghịch đảo hai vế. Bên lớn hơn trở thành bên nhỏ hơn:

$$e^{\frac1{x^2}}>\frac1{720\,x^{12}},\qquad\text{vậy}\qquad f(x)<720\,x^{12}.$$

Chia cho $x^{10}$ thì nhiều nhất còn $720x^2$, và số này dần về không. Với lũy thừa một trăm, ta lấy một mảnh đứng xa hơn của chiếc loa. Vậy là có một đường cong biết đi lên, mà gần giữa thì thấp hơn mọi lũy thừa.

![Hình 2. Mặt sàn bên cạnh x bình phương và x mũ bốn, trong mười mét đầu. Cả ba đều bắt đầu nằm ngang. Mặt sàn ở dưới thấp lâu nhất.](figs/02-vi.svg)

Từ đó suy ra các số không. Độ cao chia cho $x$ dần về không, vậy độ dốc ở giữa bằng $0$. Ngoài điểm giữa, theo quy tắc hàm hợp, độ dốc là $\frac2{x^3}\,f(x)$. Muốn có độ uốn ở giữa, ta chia nó cho $x$ thêm một lần nữa, và $f$ cũng thắng cả bốn thừa số $\frac1x$ này, vậy độ uốn bằng $0$. Mỗi đạo hàm tiếp theo chỉ đem lại thêm vài thừa số $\frac1x$, mà so với $f$ thì bao nhiêu cũng không đủ. Mọi con số ở giữa đều bằng không, không trừ số nào. Người sao chép đã đọc đúng.

::: {.verse}
**Toàn số không**

| Cao không, dốc cũng bằng không,
| Uốn thì không nốt, yên lòng kẻ ngang.
| Đi ra mười bước thênh thang,
| Sàn lên rón rén, khẽ khàng ai hay.
| Không nào cũng đúng chỗ này,
| Chỉ sai ở chỗ đem bày ra xa.
:::

## Vì sao thêm số không cũng chẳng ích gì

Với chiếc loa kèn thì mọi chuyện thật dễ. Thêm một số là phần sai nhỏ đi, và sau mười bốn số thì bác thợ khắc đã có thể bắt tay vào việc. Alice đặt cạnh nhau chiếc loa đọc ở miệng và mặt sàn đọc ở mười mét.

| Bản chép | Phần sai của chiếc loa | Phần sai của mặt sàn | Trần cho mặt sàn ít nhất phải là |
|---|---:|---:|---:|
| $T_1$ | 0,7183 | 0,37 | 0,7 |
| $T_3$ | 0,0516 | 0,37 | 8,8 |
| $T_5$ | 0,0016 | 0,37 | 265 |
| $T_9$ | 0,0000003 | 0,37 | 1,3 triệu |

Với mặt sàn, mảnh mới nào cũng là $0$. Các bản chép $0$, $0+0$, $0+0+0$ đứng yên ngay từ đầu, không còn mong gì hơn, chỉ có điều chúng không đứng ở mặt sàn. Phần dư là cả mặt sàn, và nó cứ là $37$ centimét.

![Hình 3. Phần sai của mười bản chép đầu tiên. Với chiếc loa, đọc ở miệng loa, nó tắt dần. Với mặt sàn, đọc ở mười mét, nó không hề nhúc nhích.](figs/03-vi.svg)

Có hai câu hỏi mà cả ba người đều tưởng là một. Các bản chép có dừng dần lại không? Và chúng có dừng ở đường cong không? Câu thứ hai chỉ có một vị quan tòa, là phần dư. Tại chỗ $x$, các bản chép tiến tới đường cong đúng khi phần dư $R_n(x)$ dần về không.

Còn cái góc bỏ trống? Công thức Lagrange nói rằng phần sai chính là mảnh kế tiếp, với đạo hàm lấy ở một chỗ nào đó trên đường. Với mặt sàn tại $x=1$, phần sai này là $0{,}37$. Vậy ở đâu đó giữa điểm giữa và chỗ ấy, đạo hàm cấp $n+1$ lớn bằng $0{,}37\cdot(n+1)!$. Đó là các số ở cột cuối. Với chiếc loa, một cái trần dùng được cho mọi đạo hàm, và giai thừa ở mẫu đã thắng. Ở đây, cái trần trung thực nào cũng tăng ít nhất là nhanh bằng giai thừa, nên lời hứa không bao giờ xuống dưới $37$ centimét. Hồi mùa xuân người sao chép không tìm ra cái trần nào mà bà dám ký. Bà cứ tưởng tại hôm đó mình mệt.

## Hai đường cong, một mẩu giấy

Chuyện chưa dừng ở đó, và giá có giáo sư Abel ở đây thì ông sẽ thích lắm. Hãy chồng mặt sàn lên chiếc loa: $e^x+f(x)$. Ở giữa, mặt sàn chỉ có số không để góp vào. Vậy tại đó đường cong mới cao bằng chiếc loa, dốc bằng chiếc loa, và mọi số khác cũng bằng nhau. Dưới cây đinh, nó sẽ để lại đúng mẩu giấy ấy. Ra tới mười mét, một đường cao $2{,}718$, đường kia cao $3{,}086$.

![Hình 4. Chiếc loa, và chiếc loa có mặt sàn chồng lên trên. Dưới cây đinh hai đường có cùng các con số, và mọi bản chép của chúng giống hệt nhau.](figs/04-vi.svg)

Vậy nếu chỉ có một mẩu giấy thì không ai biết được nó thuộc về đường cong nào. Người sao chép đã khôi phục đúng chiếc loa, nhưng không phải chỉ nhờ mẩu giấy. Bà còn biết đó là chiếc loa, mà chiếc loa thì giữ các đạo hàm của mình dưới một cái trần.

Định lý về các bản chép không vì thế mà sai. Nó chỉ hứa rằng gần cây đinh, bản chép $T_n$ để sót ít hơn mọi phần của $x^n$, và ở chỗ cách giữa phòng hai mét thì không ai có thể đòi hơn. Nó chưa bao giờ nói gì về các bức tường.

## Mối nối không ai nhận ra

Người sao chép đề nghị cho bào lại mặt sàn. Nhưng ông chủ đã nghĩ sang chuyện khác. Sau phòng khiêu vũ, ông muốn làm một lối dốc cho xe lăn và cho các thùng rượu, bắt đầu từ nền đất phẳng, mà lối dốc nào ông từng thấy cũng mở đầu bằng một cú xóc.

Đường cong này sinh ra là để làm việc đó. Bên trái cây đinh cứ để đất phẳng, bên phải cho mặt đường là $f$. Ở mối nối, độ cao khớp nhau, độ dốc khớp, độ uốn khớp, và mọi số sau đó cũng khớp. Hai đoạn ray cũng có thể gặp nhau như thế, còn êm hơn khúc ray có độ uốn tăng đều mà ta đã gặp hai truyện trước. Nối đường nằm ngang với $x^2$ thì độ uốn nhảy, nối với $x^3$ thì số thứ ba nhảy. Nối với $f$ thì không số nào nhảy.

Ta cũng có thể làm thế ở cả hai phía. Khi đó ta được một ngọn đồi đứng giữa đồng bằng, ra khỏi chân đồi thì độ cao đúng bằng không, và khắp nơi không có mối nối nào.

![Hình 5. Bên trái: đất phẳng chuyển thành lối dốc mà không có mối nối. Bên phải: một ngọn đồi, ra khỏi chân đồi thì phẳng hoàn toàn.](figs/05-vi.svg)

Những đường cong kiểu này có việc làm ở mọi nơi cần bật một thứ lên thật êm: một động cơ, một âm thanh, một lực. Ông chủ nhận làm lối dốc, còn phòng khiêu vũ thì để nguyên. Có điều từ hôm đó ông tự tay bưng nước chanh ra giữa sàn, và bán giá gấp đôi.

## Con đường đã đi

Trong một điểm có giấu bao nhiêu phần của đường cong? Nếu đường cong là một đa thức thì giấu tất cả. Nếu phần dư của nó dần về không, như với chiếc loa và con sóng, thì cũng là tất cả, nhưng điều này phải biết từ chính đường cong chứ không đọc được trên mẩu giấy. Nói chung thì ta chỉ có lời hứa cho một quãng nhỏ quanh cây đinh. Tối hôm đó, người sao chép viết thêm một dòng dưới tấm biển của mình: *Xin cho biết đó là loại đường cong gì.*

![Hình 6. Đường đi của cả chương. Các con số ở một điểm cho ta các bản chép, và phần dư quyết định đi tiếp ngả nào.](figs/06-vi.svg)

::: {.verse}
**Một điểm biết gì?**

| Một điểm thì biết rõ
|     Đường cong đi hướng nào,
| Dốc bao nhiêu, uốn mấy,
|     Đang ở thấp hay cao.
|
| Loa kèn và con sóng
|     Chép từ đó ra xong.
| Còn sàn nhảy thì khác,
|     Cong mà khai: toàn không.
:::

Từ cửa sau của phòng khiêu vũ nhìn ra là một đồng cỏ, nơi khách đậu xe ngựa. Ba cạnh của nó thẳng, cạnh thứ tư men theo một con suối. Ông chủ muốn biết ở đó đậu được bao nhiêu xe. Một đồng cỏ rộng bao nhiêu, nếu một cạnh của nó cong queo?

## Bí mật toán học

> **Hàm phẳng.** Cho $f(x)=e^{-1/x^2}$ với $x\ne0$ và $f(0)=0$. Khi đó $f$ có đạo hàm mọi cấp tại mọi số thực $x$, và $f^{(k)}(0)=0$ với mọi $k\ge0$. Mọi đa thức Taylor của nó với cây đinh tại $0$ đều bằng $0$, mà $f(x)>0$ với mọi $x\ne0$.
>
> **Vì sao.** Với mọi $m\ge0$ và mọi $x\ne0$, $0<e^{-1/x^2}<m!\,x^{2m}$.
>
> **Khi nào chuỗi cho lại đường cong.** Cho $f$ có đạo hàm mọi cấp tại $a$. Khi đó $\sum_{k=0}^\infty\frac{f^{(k)}(a)}{k!}(x-a)^k=f(x)$ đúng khi $R_n(x)\to0$ lúc $n\to\infty$.
>
> **Điều kiện đủ:** có một số $M$ sao cho $|f^{(n)}(t)|\le M$ với mọi $n$ và mọi $t$ giữa $a$ và $x$.

Với $x\ne0$, mỗi đạo hàm của $f$ là $f$ nhân với một đa thức của $\frac1x$. Đạo hàm đầu là $\frac2{x^3}f(x)$, đạo hàm thứ hai là $\bigl(\frac4{x^6}-\frac6{x^4}\bigr)f(x)$. Một tổng hữu hạn các mảnh như thế, đem chia cho $x$, vẫn dần về không tại $0$. Vậy từ mỗi số không ở cây đinh lại suy ra số không kế tiếp.

Tổng vô hạn ở trên là chuỗi Taylor của $f$. Chương 15 nói về các chuỗi như vậy. Các đường cong trơn có thể lạ tới đâu thì một định lý của Borel cho biết, ở đây ta chỉ nhắc tên và tạm tin: với mỗi dãy số bất kỳ đều có một đường cong có đạo hàm mọi cấp mang đúng các số ấy ở cây đinh.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Toàn số không ở một điểm chưa làm đường cong nằm ngang | Mọi người nhảy lúc mười giờ | Không suy từ một điểm ra cả đường cong |
| $e^{-1/x^2}$ thấp hơn mọi lũy thừa | Ở hai mét, nó đã thắng $x^{10}$ | Hiểu vì sao mọi số đều bằng không |
| Phần dư là quan tòa | $0+0+0$ bên cạnh $37$ centimét | Hỏi các bản chép dừng ở đâu |
| Một mẩu giấy, nhiều đường cong | Chiếc loa có mặt sàn chồng lên | Nói rõ còn phải biết thêm gì |
| Nối mà không có mối nối | Lối dốc sau phòng khiêu vũ | Bật một thứ lên thật êm |

## Thử nghĩ xem

1. Đường cong $x^2+f(x)$ có những số nào dưới cây đinh? Điểm giữa có phải chỗ trũng không?
2. Mặt sàn có độ uốn $0$ ở giữa, và mọi số sau đó cũng bằng $0$. Vậy quy tắc số đầu tiên trong truyện thứ tư không nói được gì. Điểm giữa là chỗ trũng, ngọn đồi hay bậc thềm?
3. Tại $x=2$, các bản chép của $\frac1{1-x}$ với cây đinh tại $0$ và các bản chép của mặt sàn đều hỏng. Hai cách hỏng khác nhau ở đâu?

::: {.answers}
**Lời giải.** 1. Độ uốn là $2$, mọi số khác đều bằng $0$, y như khi chỉ có $x^2$. Độ uốn dương nên đó là chỗ trũng. 2. Chỗ trũng, vì $f(0)=0$ còn ở mọi nơi khác $f(x)>0$. Quy tắc không nói gì, nhưng chính đường cong thì nói. 3. Tại $2$, các bản chép của $\frac1{1-x}$ không dừng ở đâu cả mà lớn mãi. Các bản chép của mặt sàn thì dừng ở $0$, trong khi mặt sàn ở đó cao $0{,}78$.
:::

## Ghi chú lịch sử

**Với tất cả lòng kính trọng.** Cuốn sách của Lagrange lừng danh xây cả môn giải tích trên chuỗi Taylor. Năm 1823, Augustin-Louis Cauchy cho in các bài giảng của mình ở Trường Bách khoa Paris, và trong lời nói đầu ông viết rằng ông không đi theo lối ấy, "dù kính trọng hết mực một uy tín lớn đến thế". Ông bảo chuỗi của một hàm số có thể hội tụ mà tổng của nó vẫn khác hẳn hàm số ấy. Cuối bài 38 ông đưa ra ví dụ: $e^{-1/x^2}$, và cả $e^{-x^2}+e^{-1/x^2}$, hàm này có cùng chuỗi với riêng $e^{-x^2}$.

*Nguồn: A.-L. Cauchy, "Résumé des leçons données à l'École royale polytechnique sur le calcul infinitésimal", Paris 1823, lời nói đầu và bài 38.*

**Mở đầu êm cho hố đen.** Khi hai hố đen quay quanh nhau rồi nhập làm một, đoạn cuối tín hiệu của chúng có thể chỉ nằm trong máy dò được vài vòng. Nếu cắt phăng tín hiệu tính sẵn ở hai đầu thì xuất hiện những tần số vốn không có trong đó, và báo động nhầm nhiều hơn. Năm 2010, McKechan, Robinson và Sathyaprakash đề nghị bật và tắt nó thật êm. Cửa sổ của họ chứa hàm mũ với một phân số ở số mũ, nhờ vậy các đoạn phẳng nối vào mà không có mối nối.

*Nguồn: D. J. A. McKechan, C. Robinson và B. S. Sathyaprakash, "A tapering window for time-domain templates and simulated signals in the detection of gravitational waves from coalescing compact binaries", arXiv:1003.2939.*
