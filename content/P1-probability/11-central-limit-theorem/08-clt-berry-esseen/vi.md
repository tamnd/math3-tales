---
title: Ngọn đồi khít đến đâu?
form: 2
quote: "Tôi bán biển gỗ. CẤM CHÓ bán chạy, CẤM MÈO cũng bán chạy. Còn tấm ghi TÙY LÚC thì tôi chưa bán được tấm nào."
by: "Người bán biển"
---

Chữ "khoảng" xuất hiện chín lần trên bảng giá, và ông quản chợ khoanh tròn cả chín chữ. Ở chợ này, ai bán "khoảng một cân anh đào" là được mời ra khỏi chợ. Hôm trước phiên chợ lớn, ông muốn quét dọn cả nhà mình, và cạnh mỗi chữ "khoảng" ông muốn có một con số. Vừa lúc đó, một người đẩy xe chở đầy biển gỗ đi tới. Anh đã nghe chuyện, và anh có sẵn thứ cần tìm: một tấm biển ghi 30 LÀ ĐỦ. Tổng có ba mươi số hạng thì cứ việc dùng ngọn đồi, ai mà chẳng biết. Giá một tảng phô mai. Nhưng ở chợ này, biển nào cũng phải nói đúng. Ba mươi có đủ không?

![Hình 1. Ông quản chợ, bảng giá với chữ "khoảng", và người bán biển.](figs/01-vi.svg)

## Một con số cạnh chữ "khoảng"

Ở truyện 11.2, ta đã tìm ra chữ "khoảng" có thể mang nghĩa gì. Ta vẽ cầu thang của tổng và con dốc trơn của ngọn đồi chồng lên nhau, rồi tìm độ chênh lớn nhất giữa hai bên. Biết độ chênh này thì trả lời được mọi câu hỏi dạng "xác suất để tổng không vượt quá chừng này là bao nhiêu?": ngọn đồi sai không quá độ chênh ấy. Vậy ta đi tính độ chênh. Ngoài đồng xu, con xúc xắc và vòng quay của chợ, ta lấy thêm cái giếng ở giữa chợ. Cái tời của giếng hay kẹt, và thời gian đợi một gàu nước theo phân phối mũ của chương 6, trung bình một phút: phần lớn là đợi ngắn, thỉnh thoảng mới có một lần đợi dài. Khi đó con số cần xét là tổng thời gian để $n$ người lần lượt múc xong.

| Số số hạng n | Đồng xu | Xúc xắc | Vòng quay của chợ | Đợi ở giếng |
|---:|---:|---:|---:|---:|
| 4 | 0,188 | 0,059 | 0,136 | 0,067 |
| 25 | 0,079 | 0,023 | 0,043 | 0,027 |
| 100 | 0,040 | 0,012 | 0,021 | 0,013 |
| 400 | 0,020 | 0,006 | 0,011 | 0,007 |

(Các phân phối này được cộng từng bước ở nơi khác.) Oliver đọc bảng từ trên xuống chứ không đọc ngang. "Từ 100 đến 400, số số hạng gấp bốn, còn độ chênh nào cũng giảm một nửa," cậu nói. Đúng vậy, nếu bỏ qua phần làm tròn. Độ chênh nào cũng giảm như 1 chia cho $\sqrt n$. Lấy độ chênh của đồng xu nhân với $\sqrt n$, ta được 0,375, 0,396, 0,398 và 0,399, và dãy này hầu như không nhúc nhích nữa. Đó là căn bậc hai của truyện đầu tiên. Muốn đúng thêm một chữ số thì phải có số số hạng nhiều gấp trăm lần.

![Hình 2. Độ chênh lớn nhất theo số số hạng. Khi n lớn gấp bốn, đường nào cũng giảm còn một nửa.](figs/02-vi.svg)

Trong bốn thứ, đồng xu lại tệ nhất, thật bất ngờ, vì đồng xu công bằng nhất. Khổ nỗi đồng xu có bước nhảy. Với 100 đồng xu, ở chính giữa, tại 50 mặt ngửa, cầu thang nhảy lên 0,080 chỉ trong một bậc. Một đường trơn đi qua bậc ấy thì phải sai ít nhất nửa độ cao của bậc, hoặc trước bước nhảy, hoặc sau bước nhảy. Đó là 0,040, và đổi đường cong khác cũng chẳng khá hơn. Với nửa bước của truyện 11.7 thì ta tránh được chuyện này. Thời gian đợi không có bước nhảy. Độ chênh ở đó chủ yếu do phần xiên mà ta đã cân ở truyện 11.5.

![Hình 3. Đoạn giữa của cầu thang với 100 đồng xu. Đường cong của ngọn đồi đi qua bậc ở đúng nửa độ cao.](figs/03-vi.svg)

## Một lời hứa cho mọi phân phối

Một bảng số thì tốt, nhưng bảng dừng lại ở bốn phân phối. Ông quản chợ muốn có một lời hứa viết được lên bảng giá cho mọi phân phối và mọi $n$. Có một lời hứa như thế. Andrew Berry tìm ra năm 1941, Carl-Gustav Esseen tìm ra năm 1942.

Ta cần một con số duy nhất cho hình dáng của phân phối. Lấy khoảng cách tới trung bình, bỏ dấu, nâng lên lũy thừa ba, lấy trung bình, rồi chia cho lập phương của độ lệch chuẩn. Với vòng quay của chợ, các khoảng cách là 1, 1, 1, 0 và 3. Trung bình các lập phương là $30/5=6$, lập phương của độ lệch chuẩn là $1{,}549^3=3{,}72$, và $6/3{,}72=1{,}61$. Ta gọi đó là **hệ số hình dáng**. Hệ số này không bao giờ nhỏ hơn 1. Với đồng xu thì đúng bằng 1, vì hai mặt cách trung bình như nhau. Vài giá trị nằm càng xa bên ngoài thì hệ số càng lớn. Chính vì thế mà ta lấy lũy thừa ba. Lũy thừa hai cho độ lệch chuẩn, mà độ lệch chuẩn thì đã có sẵn trong ngọn đồi. Trong lũy thừa ba, các giá trị ở xa góp phần lớn nhất: với vòng quay, một khoảng cách 3 góp 27, còn ba khoảng cách 1 cộng lại chỉ góp 3.

**Định lý Berry-Esseen** nói rằng độ chênh lớn nhất không vượt quá

$$0{,}4748\cdot\frac{\text{hệ số hình dáng}}{\sqrt n}.$$

Điều này đúng với mọi $n$, không riêng gì $n$ lớn, miễn là các số hạng độc lập, cùng phân phối và hệ số hình dáng hữu hạn. Chứng minh nằm trong quyển P3, và từ giờ tới đó ta tạm tin. Với 100 số hạng, định lý hứa như sau:

| Phân phối | Hệ số hình dáng | Lời hứa với n = 100 | Độ chênh thật |
|---|---:|---:|---:|
| Đồng xu | 1 | 0,047 | 0,040 |
| Xúc xắc | 1,28 | 0,061 | 0,012 |
| Vòng quay của chợ | 1,61 | 0,077 | 0,021 |
| Đợi ở giếng | 2,41 | 0,115 | 0,013 |

Với đồng xu, độ chênh thật đã gần chạm lời hứa. Ở trên ta đã thấy độ chênh của đồng xu vào khoảng $0{,}399/\sqrt n$. Vậy nếu thay 0,4748 bằng một số nhỏ hơn 0,399 thì đồng xu sẽ làm lời hứa sai. Với cái giếng, lời hứa rộng gấp gần chín lần. Lời hứa nào phải đúng cho mọi phân phối trên đời thì phải dè dặt, như chiếc ô mà cả con ngựa cũng phải che vừa.

![Hình 4. Lời hứa và độ chênh thật, với 100 số hạng. Độ chênh thật không lần nào thò ra ngoài.](figs/04-vi.svg)

::: {.verse}
**Chiếc ô cho tất cả**

| Thợ may ô một cỡ
| Cho người, ngựa, chuột con.
| Mưa to không ai ướt,
| Chuột đứng, chỗ vẫn còn.
|
| Chuột kêu: "Rộng quá thể,
| Cho tôi một góc thôi."
| Thợ đáp: "Tôi may sẵn,
| Nhỡ mai có chú voi."
:::

## Chiếc chuông bên giếng

Giờ quay lại tấm biển. Với ba mươi người ở giếng, độ chênh chỉ là 0,024, và người bán biển đã xòe tay chờ phô mai. Nhưng ông quản chợ muốn treo ở đó một cái chuông. Chuông phải reo khi một nhóm ba mươi người múc lâu đến mức chắc là cái tời có chuyện. Cứ một trăm nhóm mà chuông reo oan một lần thì ông chịu được.

Thời gian trung bình là 30 phút, và độ lệch chuẩn là $\sqrt{30}=5{,}48$ phút. Bên phải số 2,326, ngọn đồi có diện tích 0,01. Vậy phải đặt chuông ở $30+2{,}326\cdot5{,}48=42{,}7$ phút. Chuông đã treo lên rồi thì Alice mới cộng xong phân phối đúng:

| Ở đâu | Ngọn đồi | Đúng, với ba mươi lần đợi |
|---|---:|---:|
| trên trung bình hơn 1 độ lệch chuẩn | 0,159 | 0,157 |
| trên trung bình hơn 2,326 độ lệch chuẩn | 0,0100 | 0,0170 |
| dưới trung bình hơn 2,326 độ lệch chuẩn | 0,0100 | 0,0034 |

Ở dòng thứ nhất, ngọn đồi rất tốt. Ở dòng thứ hai, ngọn đồi chỉ sai 0,007, nhỏ hơn độ chênh lớn nhất nhiều. Nhưng đáng lẽ chỉ có 0,010 mà lại dôi ra tới 0,007! Chuông sẽ reo oan ở một trong 59 nhóm, chứ không phải một trong 100. Một cái chuông thứ hai đặt ở 17,3 phút, dành cho những nhóm nhanh đáng ngờ, sẽ reo ở một trong khoảng 290 nhóm.

![Hình 5. Phân phối của ba mươi lần đợi và ngọn đồi. Hai ô nhỏ bên dưới phóng to hai đuôi. Bên phải ngọn đồi thấp quá, bên trái ngọn đồi cao quá.](figs/05-vi.svg)

Thêm số hạng thì có đỡ hơn không? Với nhóm 300 người, cũng cái chuông ấy phải treo ở $300+2{,}326\cdot\sqrt{300}=340{,}3$ phút, và chuông reo oan với xác suất 0,0123, tức là một trong 81 nhóm. Với 3000 người thì là một trong 93 nhóm. Có đỡ hơn, nhưng chậm.

Lời hứa không vì thế mà sai. Với ba mươi người ở giếng, lời hứa nói rằng độ chênh không quá 0,21. Ngay ở đoạn giữa, điều đó cũng chẳng giúp được mấy, vì xác suất 0,5 khi ấy có thể là 0,29 hay 0,71, còn về một trường hợp trong một trăm thì lời hứa không cho biết gì. Một độ chênh nhỏ ở đoạn giữa vẫn có thể là quá lớn khi đặt cạnh một biến cố hiếm. Ai muốn biết xác suất của một trận lụt, của một kệ hàng trống trơn hay của một lần báo động nhầm thì nên tính phân phối đúng.

## Hỏi gì ở ngọn đồi

Ông quản chợ lau bảng, rồi viết ra những điều từ nay ông sẽ hỏi trước khi tin bất cứ ngọn đồi nào.

| Câu hỏi | Nếu câu trả lời không tốt |
|---|---|
| Các số hạng có độc lập không? | Chính độ lệch chuẩn đã sai, dừng ở đây |
| Có con bò nào đứng lẫn vào không? | Dùng ngọn đồi cho phần còn lại, con bò tính riêng |
| Ta có đang đếm vật nguyên không? | Cắt sớm nửa bước |
| Một số hạng xiên đến đâu? | Tính hệ số hình dáng và lời hứa |
| Ta hỏi về đoạn giữa hay về đuôi? | Ở đuôi thì dùng phân phối đúng |

Danh sách này không có số ba mươi. Với đồng xu và đoạn giữa của phân phối thì ba mươi là một con số tử tế: độ chênh lớn nhất là 0,072. Với một phân phối xiên và một biến cố hiếm thì ngay cả ba trăm cũng có thể còn quá ít, như cái chuông đã cho thấy.

Alice sang chỗ người bán biển và giúp anh sửa cho tấm biển nói đúng. Hai người bắt đầu viết tiếp sau chữ ĐỦ. Đến chiều thì tấm biển ghi: 30 LÀ ĐỦ, VỚI ĐỒNG XU, NẾU ĐỘ CHÊNH 0,09 KHÔNG LÀM BẠN KHÓ CHỊU, VÀ ĐỪNG DÙNG Ở NGOÀI RÌA. (Số 0,09 là lời hứa cho ba mươi lần gieo đồng xu, đã làm tròn.) Tấm biển giờ dài hơn cả chiếc xe, và chẳng ai muốn mua. Cuối cùng bác thợ bánh mua về. Tấm biển ấy làm kệ thì tuyệt.

![Hình 6. Giờ thì tấm biển nói đúng.](figs/06-vi.svg)

## Con đường đã đi

![Hình 7. Từ chữ "khoảng" đến một danh sách câu hỏi.](figs/07-vi.svg)

::: {.verse}
**Tấm bảng tối nay**

| Các phần chẳng vướng gì nhau,
| Không ai vác hết, đồi cao hiện dần.
| Số phần tăng gấp bốn lần,
| Độ chênh còn nửa, khi cần lại thêm.
| Xuống chân đồi lúc gần đêm,
| Chuyện trăm có một, phải đem cộng dồn.
| Ở đây chuột nhắt bé con,
| Bóng in lên vách lớn hơn voi già.
:::

Buổi tối, người ta thắp đèn trên các quầy hàng. Xe đã chất xong, bàn cân đã quét sạch, và trên bảng giá không còn chữ "khoảng" nào mà bên cạnh thiếu một con số. Người bán biển ngồi trên xe, và có ai hỏi sáng mai anh có tới phiên chợ không. Anh đáp rằng còn tùy hôm nay ra sao. Suốt mấy ngày qua chưa ai trả lời như thế, hạt cát không, đồng xu không, vòng quay cũng không. Tất cả đều quên lần trước khi sang lần sau. Nếu bước tiếp theo phụ thuộc vào bước vừa rồi thì sao?

## Bí mật toán học

> **Định lý Berry-Esseen.** Cho $X_1,X_2,\dots$ độc lập, cùng phân phối, có trung bình $\mu$, phương sai $\sigma^2>0$ và $\rho=\mathbb E\left[|X_1-\mu|^3\right]$ hữu hạn. Đặt $Z_n=\dfrac{S_n-n\mu}{\sigma\sqrt n}$. Khi đó với mọi $n\ge1$
>
> $$\sup_x\left|\mathbb P(Z_n\le x)-\Phi(x)\right|\le\frac{0{,}4748\,\rho}{\sigma^3\sqrt n}.$$
>
> (Chứng minh bằng hàm đặc trưng ở quyển P3. Con số 0,4748 có từ năm 2011.)
>
> **Tốc độ này không thể tốt hơn.** Với $n$ lần gieo một đồng xu cân đối, $n$ chẵn, độ chênh lớn nhất bằng một nửa bậc ở giữa, và $\sqrt n$ lần độ chênh ấy tiến tới $\dfrac1{\sqrt{2\pi}}=0{,}399$.
>
> **Tuyệt đối, không phải tương đối.** Chặn này dành cho hiệu. Chặn không nói gì về thương của $\mathbb P(Z_n>x)$ và $1-\Phi(x)$ khi cả hai đều nhỏ.

Cách đọc các ký hiệu: $\sup_x$ là độ chênh lớn nhất trên mọi vị trí $x$. $\Phi$ là con dốc trơn của ngọn đồi, tức là hàm phân phối của phân phối chuẩn. Chữ Hy Lạp $\rho$ (rô) là trung bình của lập phương khoảng cách, và $\rho/\sigma^3$ là hệ số hình dáng. Hệ số này không có đơn vị, nên tính bằng phút hay bằng giờ đều như nhau.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chữ "khoảng" được gắn một con số: độ chênh lớn nhất | Chín vòng khoanh trên bảng giá | Nói được câu trả lời sai tới đâu |
| Độ chênh giảm như 1 chia căn n | Số hạng gấp bốn, độ chênh còn một nửa | Tính trước cần bao nhiêu số hạng |
| Với số nguyên, độ chênh luôn còn nửa bậc | Bậc thang ở 50 mặt ngửa | Hiểu vì sao nửa bước giúp được |
| Một lời hứa cho mọi phân phối | Chiếc ô che vừa cả ngựa | Yên tâm cả khi không có phân phối đúng |
| Ở đuôi, ngọn đồi có thể sai nặng | Chiếc chuông bên giếng | Cẩn thận với biến cố hiếm |

## Thử nghĩ xem

1. Phải gieo đồng xu bao nhiêu lần thì định lý hứa độ chênh không quá 0,01?
2. Một đồng xu lệch cho mặt ngửa với xác suất 1/10. Hãy tính hệ số hình dáng. Định lý hứa gì với 400 lần gieo?
3. Người bán biển có tấm mới: 1000 LÀ ĐỦ. Có phân phối nào có hệ số hình dáng hữu hạn mà 1000 số hạng cộng lại vẫn chẳng giống ngọn đồi chút nào không?

::: {.answers}
**Lời giải.** 1. Ta cần $\sqrt n\ge47{,}48$, nên $n\ge2254{,}4$, tức là 2255 lần gieo. 2. Khoảng cách là 0,9 với xác suất 0,1 và 0,1 với xác suất 0,9. Trung bình các lập phương là $0{,}0729+0{,}0009=0{,}0738$. Độ lệch chuẩn là 0,3, lập phương là 0,027. Hệ số hình dáng là 2,73. Với 400 lần gieo, độ chênh không quá $0{,}4748\cdot2{,}73/20=0{,}065$. 3. Có. Lấy một đồng xu cho mặt ngửa với xác suất 1 phần 1000. Khi đó 1000 lần gieo không ra mặt ngửa nào với xác suất 0,37, như kèn tuba ở truyện 11.4. Vậy tại số 0 phân phối có một bậc cao 0,37, còn bên trái số 0 không có gì hết. Hệ số hình dáng của đồng xu này khoảng 32, và lời hứa chỉ là 0,47.
:::

## Ghi chú lịch sử

**Cuộc đua tới một con số nhỏ.** Định lý nói rằng có một số cố định dùng được cho mọi phân phối, nhưng không nói số nào. Năm 1956, Esseen chỉ ra rằng không số nào dưới 0,4097 có thể đúng. Từ phía trên, người ta dừng ở 0,7655 cho tới khi Irina Shevtsova đạt 0,7056 vào năm 2006. Năm 2009, nhiều bài báo nối nhau chỉ trong vài tháng: Ilya Tyurin đưa ra 0,5894 vào tháng sáu và 0,4785 vào tháng mười một. Tháng 11 năm 2011, Shevtsova chứng minh được 0,4748. Năm 1967, Vladimir Zolotarev đã phỏng đoán rằng con số đúng chính là 0,4097, và khi bà viết bài báo ấy thì chưa ai chứng minh hay bác bỏ được.

*Nguồn: I. Shevtsova, On the absolute constants in the Berry-Esseen type inequalities for identically distributed summands, arXiv 1111.6554, 2011.*
