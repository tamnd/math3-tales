---
title: Một vòng xoay hai ngọn đồi
form: 2
quote: "Đĩa lót là một cái đĩa nhỏ được thuê để xin lỗi thay cho tách trà."
by: "Giáo sư Abel, trong giờ uống trà"
---

Khay trà phải leo ba tầng lầu, và dọc đường mấy cái tách thường tự ý đi dạo một chút. Ông Bodmur không cấm được. Nhưng suốt nhiều năm, với mỗi cái đĩa lót được mang lên tới nơi, ông đã đo xem tách trà nằm lệch khỏi tâm đĩa bao nhiêu: bao nhiêu milimét sang phải và bao nhiêu milimét về phía trước. Lệch sang trái hay lùi về sau thì ông ghi dấu trừ.

![Hình 1. Đĩa lót nhìn từ trên xuống. Tách trà nằm lệch sang phải 1,5 milimét và lùi về sau 1 milimét so với tâm.](figs/01-vi.svg)

Mỗi độ lệch trong hai độ lệch ấy đều tuân theo ngọn đồi của Chương 6. Trung bình là $0$, độ lệch chuẩn là $1$ milimét, và trong $1000$ tách có chừng $683$ tách lệch sang phải hay sang trái chưa đến $1$ milimét. Độ lệch kia cũng y như vậy. Hai độ lệch có độc lập với nhau không thì nhìn một ngọn đồi chẳng thể biết được. Họ giả sử là có, và trong sổ của ông Bodmur không có gì trái với điều đó.

Cho buổi tối trên giấy, bây giờ cái máy phải tạo ra những độ lệch như thế. Đọc ngược thì không xong, vì diện tích dưới ngọn đồi không có công thức. Ngăn kéo cũng không xong, vì ngọn đồi kéo dài mãi về cả hai phía. Oliver đề nghị: "Vậy thì lấy cả hai độ lệch cùng một lúc." Nghe như công việc vừa tăng gấp đôi.

## Đám mây không có góc

Cậu chồng tất cả đĩa lót của mùa đông trước lên nhau, trên giấy thôi, và chấm một chấm cho mỗi cái tách. Thế là thành một đám mây, dày ở giữa, mỏng dần ra ngoài. Tại chỗ cách tâm $x$ về bên phải và $y$ về phía trước, đám mây dày bao nhiêu?

Theo chiều ngang, ngọn đồi có độ dày $0{,}399\cdot e^{-x^2/2}$; theo chiều dọc cũng thế, với $y$. Hai độ lệch độc lập nên ta nhân hai độ dày với nhau, như ở Chương 7. Các hệ số cho $0{,}399\cdot0{,}399=0{,}159$, còn ở phần số mũ thì hai bình phương được cộng lại:

$$ 0{,}159\cdot e^{-(x^2+y^2)/2}. $$

Mà theo Pythagoras, $x^2+y^2$ chính là bình phương của khoảng cách $r$ tới tâm. Vậy độ dày chỉ phụ thuộc vào khoảng cách. Trên mỗi vòng tròn quanh tâm, đám mây dày như nhau ở mọi chỗ. Oliver xoay tờ giấy một phần tư vòng, rồi xoay thêm một chút nữa, và sau đó chẳng ai nói được lúc đầu bên nào là bên phải.

![Hình 2. Hai ngọn đồi ở hai mép và đám mây của chúng. Mỗi ngọn đồi có hướng riêng, đám mây thì không.](figs/02-vi.svg)

Từ đó họ biết được hai điều. Tách trà có thể trượt theo mọi hướng, không hướng nào được ưu ái. Và biết hướng cũng chẳng biết thêm gì về khoảng cách. Vậy một số công bằng lo việc xoay cái tách, còn số thứ hai, độc lập với số thứ nhất, phải cho biết tách đã trượt bao xa. Nhưng bao xa?

## Những vành khuyên rộng bằng nhau

Oliver thì làm gì cũng thích chia đều, nên định lấy khoảng cách trải đều từ $0$ đến $3$ milimét. Như thế, trong $1000$ tách sẽ có $33$ tách nằm cách tâm chưa đến một phần mười milimét. Thật ra chỉ có chừng $5$ tách, vì cái đĩa bé tí ấy hầu như chẳng có chỗ cho tách nào.

Vậy phải tính xem có bao nhiêu chỗ. Hình tròn bán kính $r$ có diện tích $\pi r^2$. Vì thế Alice không chia thành những vành có bề ngang bằng nhau mà thành những vành có diện tích bằng nhau. Cô dùng một nửa bình phương khoảng cách và gọi là $t$:

$$ t=\frac{r^2}{2}. $$

Khi đó hình tròn có diện tích $2\pi t$. Mỗi lần $t$ tăng thêm một nửa, hình tròn lại có thêm một vành diện tích $\pi$; vành ngoài hẹp mà dài, vành trong rộng mà ngắn.

| Vành | Nửa bình phương $t$ | Khoảng cách $r$ | Trong 1000 tách |
|---|---|---|---:|
| 1 | 0 đến 0,5 | 0 đến 1 | 393 |
| 2 | 0,5 đến 1 | 1 đến 1,414 | 239 |
| 3 | 1 đến 1,5 | 1,414 đến 1,732 | 145 |
| 4 | 1,5 đến 2 | 1,732 đến 2 | 88 |
| phần còn lại | trên 2 | trên 2 | 135 |

![Hình 3. Bốn mảnh có diện tích bằng nhau. Càng ra ngoài, đám mây trên mảnh càng mỏng.](figs/03-vi.svg)

Các vành đã rộng như nhau thì chỉ còn độ dày là đáng kể, và độ dày là $0{,}159\cdot e^{-t}$. Ra thêm một vành, ở những chỗ tương ứng độ dày giảm đi, chỉ còn $e^{-1/2}=0{,}607$ lần. Vậy số tách trên mỗi vành bằng $0{,}607$ lần số tách trên vành trước: từ $393$ ta được $239$, rồi $145$, rồi $88$. Thế nên phần nằm ngoài vành thứ nhất cũng giống như cả đám mây, chỉ có điều số tách còn $0{,}607$ lần. Sau mỗi vành nữa, trong số còn lại vẫn có $0{,}607$ phần nằm bên ngoài. Với những vành hẹp hơn cũng vậy, mỗi loại vành có hệ số riêng, nên phần nằm ngoài $t$ bao giờ cũng là $e^{-t}$.

Phân phối này Alice đã gặp. Đó chính là thời gian đợi trà, ba buổi tối trước. Khi ấy phần khách phải đợi lâu hơn $t$ phút là $e^{-t/10}$. Nửa bình phương khoảng cách cũng giống như một lần đợi trà, với trung bình là $1$ phút chứ không phải $10$. Mà thời gian đợi trà thì đọc ngược được.

## Một vòng xoay

Vậy một số công bằng $u$ cho $t=-\ln(1-u)$, và từ $t=\frac{r^2}{2}$ ta có khoảng cách $r=\sqrt{2t}$. Số công bằng thứ hai, $v$, cho biết hướng: đó là phần $v$ của một vòng tròn, tính từ bên phải quay dần về phía trước. Sau đó chỉ việc đọc xem tách lệch sang phải bao nhiêu và về phía trước bao nhiêu. Hai độ lệch ấy là $r$ nhân với cosin và $r$ nhân với sin của góc, bởi cosin và sin được đặt ra chính là để nói điều này về một điểm trên vòng tròn.

| Hai số công bằng $u$; $v$ | Khoảng cách | Góc | Sang phải | Về trước |
|---|---:|---:|---:|---:|
| 0,0164; 0,2294 | 0,18 | 82,6° | 0,02 | 0,18 |
| 0,7712; 0,1653 | 1,72 | 59,5° | 0,87 | 1,48 |
| 0,8112; 0,8143 | 1,83 | 293,1° | 0,72 | $-1{,}68$ |
| 0,7937; 0,6159 | 1,78 | 221,7° | $-1{,}33$ | $-1{,}18$ |

![Hình 4. Tách trà thứ hai. Số 0,7712 cho khoảng cách 1,72, còn số 0,1653 cho góc 59,5 độ.](figs/04-vi.svg)

Bây giờ hai độ lệch có thật sự độc lập không? Dù sao thì cả hai cũng dùng chung một khoảng cách và một góc. Hãy hỏi đám mây. Những cái tách được tạo ra như thế có đúng tỉ lệ trên từng vành, và trên mỗi vành chúng trải đều. Vậy đám mây của chúng ở đâu cũng dày đúng như đám mây của hai ngọn đồi độc lập. Đã cùng một đám mây thì cùng mọi xác suất, dù ta hỏi điều gì về bên phải và phía trước. Hai số công bằng đã thành hai độ lệch độc lập, mà không phải bỏ đi con số nào.

::: {.verse}
**Tách trà trượt đi**

| Tách trà trượt lệch về đâu,
| Hỏi quanh cái đĩa, lắc đầu chẳng hay.
| Một con số để tách xoay,
| Một con số nữa dang tay đo dài.
| Đem chia ngang dọc làm hai,
| Phần ngang chẳng hé cho ai điều gì.
| Dọc kia muốn biết, xin đi
| Đo riêng phần dọc, đoán chi cho phiền.
:::

Tối ấy cái máy tạo ra $500$ cái tách. Theo chiều ngang, $359$ tách lệch chưa đến $1$ milimét; theo chiều dọc là $355$ tách. Con số dự kiến là $341$, xê dịch chừng $10$. Lệch hơn $2$ milimét thì có $21$ và $18$ tách, trong khi dự kiến là $23$, xê dịch chừng $5$. Tất cả đều nằm trong vòng hai lần độ lệch thường gặp.

![Hình 5. 500 cái tách do cái máy tạo ra. Hai vòng tròn có bán kính 1 và 2.](figs/05-vi.svg)

## Những chỗ dễ sai

Ông Bodmur mỏi tay, nên đề nghị dùng cùng một con số cho cả khoảng cách lẫn góc. Các vị khách là họa sĩ khen nức nở. Mọi cái tách nằm trên một đường xoắn ốc, vì tách nào trượt ít thì luôn trượt sang phải, còn tách nào trượt xa thì luôn đã quay gần trọn vòng.

![Hình 6. Bên trái, khoảng cách trải đều từ 0 đến 3 nên tách chen chúc ở giữa. Bên phải, một con số phải lo cả hai việc.](figs/06-vi.svg)

Giáo sư Abel đến lấy tách trà thứ ba, và ông biết một công thức nấu nướng cũ hơn: cộng mười hai số công bằng rồi trừ đi $6$. Kỳ vọng là $12\cdot\frac12-6=0$, phương sai là $12\cdot\frac1{12}=1$, và theo Chương 11 thì một tổng như thế gần với ngọn đồi. Ở gần giữa, cách này khá tốt. Trong $1000$ tách có chừng $45$ tách lệch hơn $2$ milimét, cũng như ở ngọn đồi. Nhưng trong một triệu tách chỉ có $17$ tách lệch hơn $4$, còn ngọn đồi đòi $63$. Lệch hơn $6$ thì không bao giờ xảy ra, vì mười hai số công bằng cộng lại nhiều nhất là $12$. Ai muốn hỏi về những sự cố hiếm thì cách này cho câu trả lời sai. Các số đếm ở đây được tính ở nơi khác.

## Cái khay nặng

Khi khay nặng, tách trà trung bình trượt sang phải $2$ milimét, với độ lệch chuẩn $1{,}5$. Chẳng cần cách làm mới nào cả. Lấy độ lệch $z$ từ cái máy, kéo giãn rồi dời đi: $2+1{,}5\,z$.

Hai cái tách trên cùng một khay lại là chuyện khác. Chúng trượt cùng nhau, vì cùng đi qua những bậc thang ấy. Gọi $z_1$ và $z_2$ là hai độ lệch độc lập từ cái máy. Tách thứ nhất nhận $z_1$, tách thứ hai nhận $0{,}6\,z_1+0{,}8\,z_2$. Với các số độc lập, phương sai cộng lại được, mỗi phương sai nhân với bình phương hệ số của mình, và $0{,}6^2+0{,}8^2=1$. Vậy tách thứ hai cũng có độ lệch chuẩn $1$. Trong độ lệch của tách này có phần của tách thứ nhất với hệ số $0{,}6$, và đó đúng là hệ số tương quan của hai tách, như ở Chương 7.

Độ lệch của tách thứ hai có còn là một ngọn đồi không? Điểm $(0{,}6;\ 0{,}8)$ cách tâm đúng $1$. Vậy $0{,}6\,z_1+0{,}8\,z_2$ cho biết một cái tách đã trượt bao xa theo hướng xiên này. Mà đám mây nhìn từ phía nào cũng như nhau, nên theo hướng nào ta cũng thấy cùng một ngọn đồi.

![Hình 7. Độ lệch của 500 cặp tách trên cùng một khay. Bây giờ đám mây nằm xiên, hệ số tương quan là 0,58, gần với 0,6.](figs/07-vi.svg)

## Con đường đã đi

![Hình 8. Từ hai số công bằng đến hai độ lệch độc lập.](figs/08-vi.svg)

Thế là đã đủ mọi thứ cho một buổi tối ở khách sạn: trà, con cọp, túi nước nóng và những cái tách. Ông Bodmur muốn biết ngay sẽ phải dọn sữa ra bao nhiêu buổi tối. Ông bảo cứ cho con cọp giấy đi rồi đếm. Oliver đã nắm sẵn tay quay. Nhưng Alice muốn biết một điều trước đã. Nếu họ đếm và được một con số, thì con số ấy có thể sai bao nhiêu?

## Bí mật toán học

Lấy hai số công bằng độc lập $u$ và $v$.

> **Vòng xoay:** khoảng cách là $r=\sqrt{-2\ln(1-u)}$, còn góc $\theta$ là phần $v$ của một vòng tròn. Khi đó
>
> $$ z_1=r\cos\theta,\qquad z_2=r\sin\theta $$
>
> độc lập với nhau, và mỗi số có phân phối chuẩn với kỳ vọng $0$ và phương sai $1$.
>
> **Vì sao:** độ dày chung chỉ phụ thuộc vào $r$. Vì thế góc có phân phối đều và độc lập với $r$, còn xác suất để khoảng cách lớn hơn $r$ là $e^{-r^2/2}$.
>
> **Mọi ngọn đồi khác:** $\mu+\sigma z_1$ có kỳ vọng $\mu$ và độ lệch chuẩn $\sigma$.
>
> **Một cặp có hệ số tương quan $\rho$:** $z_1$ và $\rho z_1+\sqrt{1-\rho^2}\,z_2$.

Hãy đọc $-2\ln(1-u)$ là "hai lần một thời gian đợi trà có trung bình $1$", và đó là bình phương của khoảng cách. Các chữ $\mu$, $\sigma$ và $\rho$ là kỳ vọng, độ lệch chuẩn và hệ số tương quan; số $\rho$ phải nằm giữa $-1$ và $1$. Cách làm này chính xác nếu các số công bằng là lý tưởng. Có một bước trong lập luận mà ở đây ta đành tin theo Chương 7: khi độ dày như nhau trên mỗi vòng tròn thì được phép đếm theo từng vành. Các vành còn giải thích con số lạ $0{,}159$. Đó là $\frac1{2\pi}$, vì diện tích mỗi vành bằng $2\pi$ lần bước tăng của $t$, và tất cả các tách cộng lại phải được $1$. Vậy số $0{,}399$ của ngọn đồi là $\frac1{\sqrt{2\pi}}$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đám mây tròn | Không ai biết đâu là bên phải | Tách riêng hướng và khoảng cách |
| Các vành cùng diện tích | Nửa bình phương khoảng cách | Nhận ra thời gian đợi trà ở trong đó |
| Hai số đổi hai số | Một số trượt, một số xoay | Tạo hai số chuẩn độc lập |
| Mười hai số trừ 6 | Không bao giờ vượt quá 6 | Một cái bẫy khi hỏi về sự cố hiếm |
| Kéo giãn, dời đi, pha trộn | Cái khay nặng | Có mọi kỳ vọng, độ lệch chuẩn và tương quan |

## Thử nghĩ xem

1. Cái máy cho $u=0{,}8647$ và $v=0{,}25$. Tách trà nằm ở đâu? Bạn có thể dùng $-\ln(0{,}1353)=2$.
2. Trong $1000$ tách, có bao nhiêu tách nằm cách tâm đĩa hơn $3$ milimét? Bạn có thể dùng $e^{-4{,}5}=0{,}011$. Nếu chỉ xét một ngọn đồi thì chưa đến $3$ tách trong $1000$ lệch sang phải hay sang trái hơn $3$ milimét. Vì sao hai điều này không mâu thuẫn?
3. Làm sao tạo độ lệch của hai cái tách có hệ số tương quan $0{,}8$? Và từ $z=-0{,}5$, làm sao tạo một độ lệch có kỳ vọng $5$ và độ lệch chuẩn $2$?

::: {.answers}
**Lời giải.** 1. Ở đây $1-u=0{,}1353$, nên nửa bình phương khoảng cách là $2$, bình phương là $4$ và khoảng cách là $2$. Một phần tư vòng dẫn từ bên phải lên phía trước. Vậy tách nằm lệch sang phải $0$ và về phía trước $2$ milimét. 2. Nửa bình phương là $\frac92=4{,}5$, nên có chừng $11$ tách. Một cái tách có thể ở xa tâm mà không lệch nhiều sang phải hay sang trái: có thể tách đã trượt về phía trước, hoặc trượt khá nhiều theo cả hai chiều. 3. Tách thứ nhất nhận $z_1$, tách thứ hai nhận $0{,}8\,z_1+0{,}6\,z_2$, vì $\sqrt{1-0{,}8^2}=0{,}6$. Độ lệch kia là $5+2\cdot(-0{,}5)=4$.
:::

## Ghi chú lịch sử

**Hai trang giấy.** Tháng 6 năm 1958, George Box và Mervin Muller công bố bài *A Note on the Generation of Random Normal Deviates*. Bài viết chiếm hai trang 610 và 611 của tạp chí, và phương pháp ấy đến nay vẫn mang tên hai ông. Ban đầu Box học hóa. Trong Thế chiến thứ hai, ông phải đánh giá các thí nghiệm về tác hại của khí độc cho quân đội Anh. Kết quả dao động nhiều đến mức ông xin một nhà thống kê đến giúp. Không có ai, thế là ông mua sách về tự học thống kê. Năm 1957 ông trở thành giám đốc một nhóm nghiên cứu phương pháp thống kê ở Princeton.

*Nguồn: Thông tin về bài báo trong The Annals of Mathematical Statistics 29 (2), 1958, crossref.org; MacTutor, George Edward Pelham Box, mathshistory.st-andrews.ac.uk.*

**Tìm hướng mà không cần bảng.** Muốn dùng một góc thì phải có cosin và sin, mà các máy tính đời đầu tính những thứ ấy rất chậm. Năm 1951, John von Neumann mô tả một đường vòng, và đường ấy dùng đến ngăn kéo hôm qua. Ta lấy một điểm trong hình vuông và bỏ đi nếu điểm nằm ngoài phần tư hình tròn vẽ quanh một góc của hình vuông. Với một điểm được giữ, không hướng nào được ưu ái, còn sin thì bằng một trong hai cạnh của điểm ấy chia cho khoảng cách tới góc vuông. Dấu thì tung đồng xu mà chọn. Phần được giữ lại là $\frac{\pi}{4}$, chừng $0{,}785$.

*Nguồn: John von Neumann, Various Techniques Used in Connection with Random Digits, National Bureau of Standards, Applied Mathematics Series 12, 1951, trang 36 đến 38, mcnp.lanl.gov.*
