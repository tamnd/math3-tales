---
title: Tính tay một nghìn đồng xu
form: 2
quote: "Tôi từng được làm giải nhất hai lần. Chẳng ai đếm nổi tới đó, nên tôi lại đi bộ về nhà."
by: "Một con ngỗng xám trong chợ"
---

Trên bàn có một nghìn đồng xu, và bên cạnh chúng là một con ngỗng. Ông quản chợ đã trút hết ngăn kéo tiền ra, vì ông vừa nghĩ được một trò chơi cho phiên chợ lớn, và con ngỗng là giải nhất. Ông đã viết sẵn lên bảng giá: *Gieo một nghìn đồng xu. Đúng năm trăm mặt ngửa thì được một con ngỗng.* Ông cần biết trước nên đặt mua bao nhiêu con ngỗng. Nếu mỗi tối có bốn mươi người chơi thì mấy người sẽ cắp ngỗng về nhà?

Mô hình của ta: mỗi đồng xu ngửa với xác suất 1/2, và các đồng xu độc lập với nhau. Trước khi đọc tiếp, bạn hãy tự đoán thử: xác suất có đúng 500 mặt ngửa là bao nhiêu? Oliver bảo là một nửa, vì với chừng ấy đồng xu cân đối thì còn ra gì khác được nữa. Alice thì nhận xét rằng số mặt ngửa có 1001 khả năng, từ 0 đến 1000, và cô đoán là 1/1001. Con ngỗng không nói gì, chỉ quay sang nhìn mấy con ngỗng kia.

![Hình 1. Trò chơi cho phiên chợ lớn. Mỗi tối bốn mươi người chơi, mỗi người một nghìn đồng xu, và một giải nhất chỉ muốn ở lại.](figs/01-vi.svg)

## Dải giấy quấn quanh hàng phô mai

Nhờ bàn đinh, ta đã biết cách tìm một xác suất như thế. Mọi dãy gồm một nghìn mặt ngửa sấp đều có cùng xác suất, và có tất cả $2^{1000}$ dãy. Vậy ta đếm những dãy có đúng 500 mặt ngửa rồi chia:

$$\frac{1000!}{500!\cdot500!}\cdot\frac1{2^{1000}}.$$

Ký hiệu $1000!$ là tích của tất cả các số nguyên từ 1 đến 1000. Phân số thứ nhất đếm số cách chọn ra 500 đồng xu ngửa. Ông quản chợ lấy một cuộn giấy và bắt đầu nhân. Số $1000!$ có 2568 chữ số, dải giấy quấn trọn một vòng quanh hàng phô mai. Số $500!$ còn tới 1135 chữ số, và $2^{1000}$ có 302 chữ số. Cả ba đều là những gã khổng lồ, mà ta chỉ cần một con số nhỏ, nằm giữa 0 và 1.

Giáo sư Abel ra chợ mua phô mai, bèn đẩy một mảnh giấy qua mặt bàn. Trên giấy là công thức mang tên James Stirling. Công thức ấy cho biết tích $1\cdot2\cdots m$ lớn chừng nào mà không cần nhân:

$$m!\approx\sqrt{2\pi m}\left(\frac me\right)^m.$$

Có thể đọc thế này. Tích ấy gần như lớn bằng khi cả $m$ thừa số đều là $m/e$, tức là hơn một phần ba của $m$ một chút, còn căn bậc hai đứng trước thì sửa nốt phần còn lại. Công thức này ta tạm tin, cách chứng minh nằm trong quyển giải tích (N1, chương 12). Nhưng ta thử được.

| m | m! | Công thức Stirling | Công thức so với m! |
|---:|---:|---:|---:|
| 1 | 1 | 0,9 | 92,2% |
| 2 | 2 | 1,9 | 96,0% |
| 5 | 120 | 118,0 | 98,3% |
| 10 | 3 628 800 | 3 598 695,6 | 99,2% |

Dòng cuối sai tới ba mươi nghìn. Nhưng tính theo tỉ lệ thì sai số càng lúc càng nhỏ, và ta sắp làm phép chia, nên chỉ tỉ lệ là đáng kể. Bây giờ hãy đặt công thức vào cả ba chỗ. Tích lớn cho $(1000/e)^{1000}=2^{1000}\cdot(500/e)^{1000}$. Hai tích nhỏ cho $(500/e)^{500}$ hai lần, nên phần này triệt tiêu. Còn $2^{1000}$ thì triệt tiêu với số tất cả các dãy. Chỉ còn lại ba dấu căn:

$$\frac{\sqrt{2\pi\cdot1000}}{\sqrt{2\pi\cdot500}\cdot\sqrt{2\pi\cdot500}}=\frac1{\sqrt{500\pi}}\approx0{,}0252.$$

![Hình 2. Số chữ số của những gã khổng lồ. Số chữ số chỉ cho biết độ lớn áng chừng, không đem cộng trừ được. Rút gọn xong chỉ còn một số lớn hơn 1/40 một chút.](figs/02-vi.svg)

Như vậy là cứ 39,6 ván mới có một ván. Một chiếc máy chịu khó tính đủ mọi chữ số cũng ra 39,6. Vậy 500 là số mặt ngửa dễ gặp nhất, thế mà khoảng bốn mươi ván mới gặp được một lần. Tính trung bình, mỗi tối chuẩn bị một con ngỗng là vừa. Oliver đã tưởng rằng điều dễ xảy ra nhất thì phải là điều dễ xảy ra. Alice đã tưởng rằng một nghìn lẻ một con số thì phải có xác suất bằng nhau, và đó lại là cái nhầm cũ với mười ba chiếc ô.

::: {.verse}
**Ngỗng ngồi đếm**

| Nghìn xu trên mặt bàn già,
| Ngửa năm trăm đúng, ngỗng là của anh.
| Khách gieo, khách đếm thật nhanh,
| Thừa hai, thiếu bảy, lại đành gieo thêm.
| Ngỗng ngồi tính nhẩm trong đêm:
| Mỗi ngày chừng có một em ra đi.
| Số hay gặp nhất, lạ kỳ,
| Bốn mươi ván mới có khi một lần.
:::

## Những bước lẻ

Còn 501 mặt ngửa, hay 510 thì sao? Ta không cần gọi thêm gã khổng lồ nào. Ta đi từ giữa xuống từng bước một, và mỗi bước lại hỏi xác suất mất đi bao nhiêu phần.

Thử với bốn đồng xu trước. Có 6 dãy hai mặt ngửa, và trong mỗi dãy ta có thể lật một trong hai đồng sấp lên. Tất cả là $6\cdot2=12$ cách lật, cách nào cũng cho một dãy ba mặt ngửa. Nhưng mỗi dãy như thế được gặp ba lần, ứng với từng mặt ngửa. Viết N là ngửa, S là sấp, thì NNNS đến từ SNNS, từ NSNS và từ NNSS. Vậy chỉ có $12/3=4$ dãy ba mặt ngửa, và hệ số là $\frac23$. Với một nghìn đồng xu, mỗi dãy 500 mặt ngửa có 500 đồng sấp để lật, còn mỗi dãy 501 mặt ngửa được gặp 501 lần. Hệ số là $\frac{500}{501}$. Ở bước sau, hệ số là $\frac{499}{502}$, rồi $\frac{498}{503}$, cứ thế tiếp tục. Mỗi bước, tử số bớt một và mẫu số thêm một, nên hiệu của chúng là 1, 3, 5 rồi 7:

$$1-\frac1{501},\qquad1-\frac3{502},\qquad1-\frac5{503},\qquad1-\frac7{504}.$$

Các mẫu số đều gần bằng 500, chừng nào ta chưa đi quá xa. Mà với một số $u$ nhỏ thì giải tích cho biết $1-u$ gần bằng $e^{-u}$, trong đó $e$ là số $2{,}718\ldots$ Chẳng hạn $1-0{,}01=0{,}99$, còn $e^{-0{,}01}=0{,}99005$. Nhân các lũy thừa như thế với nhau thì cộng các số mũ:

$$e^{-1/500}\cdot e^{-3/500}\cdot e^{-5/500}\cdots=e^{-(1+3+5+\cdots)/500}.$$

Sau $d$ bước, tổng trong ngoặc đi đến số lẻ thứ $d$, và một tổng như thế luôn là số chính phương, bằng $d\cdot d$.

![Hình 3. Một, ba, năm, bảy: mỗi số lẻ là một mảnh hình chữ L làm cạnh hình vuông dài thêm một đơn vị. Vì thế 1 + 3 + 5 + 7 = 16.](figs/03-vi.svg)

Vậy cột đứng cách giữa $d$ bước cao bằng khoảng $e^{-d^2/500}$ lần cột ở giữa. Ta đem so với các tích tính đúng:

| Số mặt ngửa | Số bước d | Tỉ lệ đúng so với cột giữa | Theo công thức |
|---:|---:|---:|---:|
| 501 | 1 | 0,9980 | 0,9980 |
| 510 | 10 | 0,8189 | 0,8187 |
| 516 | 16 | 0,5996 | 0,5993 |
| 532 | 32 | 0,1291 | 0,1290 |
| 550 | 50 | 0,0067 | 0,0067 |

Bây giờ hãy nhìn bằng chiếc thước của truyện 11.1. Một đồng xu có phương sai 1/4, nên số mặt ngửa có phương sai $1000\cdot\frac14=250$ và độ lệch chuẩn $\sqrt{250}\approx15{,}81$. Một chỗ cách giữa $x$ độ lệch chuẩn thì có $d^2=250x^2$, và $d^2/500$ trở thành $x^2/2$. Ta đã đến $e^{-x^2/2}$, và đó chính là ngọn đồi. Bình phương trong đó đến từ tổng các số lẻ, còn số $\pi$ đến từ công thức Stirling.

![Hình 4. Các cột từ 450 đến 550 mặt ngửa và ngọn đồi. Cột ở giữa cao 1/39,6.](figs/04-vi.svg)

## Từ cột đến tấm ván

Ông quản chợ muốn rộng rãi hơn. Ông hỏi nếu ai được từ 490 đến 510 mặt ngửa cũng thưởng ngỗng thì sao. Đó là tổng của 21 cột. Mỗi cột rộng đúng một mặt ngửa, nên có thể coi là một tấm ván, và xác suất là diện tích tấm ván ấy. Các tấm ván đứng từ 489,5 đến 510,5, tức là ra mỗi bên $10{,}5/15{,}81=0{,}664$ độ lệch chuẩn. Phần diện tích dưới ngọn đồi từ $-0{,}664$ đến $0{,}664$ là 0,4934. Cộng đúng từng cột thì được 0,4933. Gần như cứ hai người chơi là một người thắng.

![Hình 5. Những tấm ván từ 490 đến 510 mặt ngửa. Gộp lại, chúng gần bằng phần diện tích dưới ngọn đồi từ 489,5 đến 510,5.](figs/05-vi.svg)

Ở truyện 11.1, ta mới chỉ nói rằng các đồng xu dẫn tới ngọn đồi. Đây là lý do. Trên chiếc thước độ lệch chuẩn, các tấm ván của $n$ đồng xu rộng $1/\sqrt{n/4}$. Càng nhiều đồng xu, ván càng mỏng, và tổng của thật nhiều tấm ván mỏng dưới một đường cong sẽ thành diện tích dưới đường cong ấy. Tích phân chính là như vậy. Những cột ở tít ngoài xa, nơi công thức của ta không còn đúng, thì gộp lại cũng có xác suất quá nhỏ, chẳng làm hỏng được gì. Điều này suy ra từ bất đẳng thức Chebyshev ở chương 10.

Đồng xu cũng chẳng cần cân đối. Nếu đồng xu ngửa với xác suất $p$ và sấp với xác suất $q=1-p$ thì điểm giữa là $np$, phương sai là $npq$, và cũng cách tính ấy dẫn tới cũng ngọn đồi ấy. Với $p=0{,}3$ và 100 lần gieo, không cột nào lệch khỏi đường cong quá 0,0018, trong khi cột cao nhất cao khoảng 0,087.

## Đồng xu đứng trên cạnh

Rồi ông quản chợ chơi thử trò của mình, và trong một nghìn đồng xu có một đồng đứng nguyên trên cạnh. Ông mê tít. *Tám đồng đứng trên cạnh được mười con ngỗng*, ông viết. Giả sử một đồng xu đứng như thế với xác suất 0,002, tức là trung bình một nghìn đồng có hai. Khi đó trung bình là $1000\cdot0{,}002=2$ và độ lệch chuẩn là $\sqrt{1000\cdot0{,}002\cdot0{,}998}\approx1{,}41$. Ông hỏi ngọn đồi xem xác suất có tám đồng trở lên là bao nhiêu, tức là phần diện tích bên phải số 7,5, mép tấm ván của số 8. Ngọn đồi đáp: cứ 20 000 ván mới có một ván.

Câu trả lời đúng là khoảng 930 ván đã có một ván. Con số này tính từ các cột chính xác, mà các cột ấy chẳng có dáng đồi chút nào.

| Số đồng đứng trên cạnh | 0 | 1 | 2 | từ 3 trở lên |
|---|---:|---:|---:|---:|
| Xác suất | 0,135 | 0,271 | 0,271 | 0,323 |

![Hình 6. Số đồng xu đứng trên cạnh. Đường cong có cùng trung bình và độ lệch chuẩn vẫn có một phần diện tích ở bên trái số 0. Trong khung nhỏ, mọi chiều cao được phóng to 120 lần: ở đó đường cong quá thấp.](figs/06-vi.svg)

Khoảng 4% diện tích dưới đường cong nằm bên trái số $-0{,}5$, nơi không số đồng xu nào có mặt được. Gieo tới một nghìn đồng, nhưng trung bình chỉ có hai đồng góp được gì vào tổng. Với những chuyện hiếm đã có một phân phối khác, phân phối Poisson ở chương 5. Ngọn đồi cần một điểm giữa cách cả hai đầu nhiều độ lệch chuẩn, và người ta thường theo quy tắc: chỉ dùng khi $npq$ ít nhất là 10. Ở đây $npq$ chưa tới 2, và ông quản chợ lau sạch bảng.

## Con đường đã đi

![Hình 7. Đường đi từ một nghìn đồng xu đến ngọn đồi.](figs/07-vi.svg)

::: {.verse}
**Những bước lẻ**

| Bước đầu, đồi xuống một,
| Bước nhì, xuống thêm ba,
| Rồi năm, rồi lại bảy,
| Số lẻ nối dài ra.
|
| Một với ba là bốn,
| Thêm năm thành chín ngay.
| Cộng toàn những số lẻ,
| Hình vuông hiện ra đây.
|
| Những gã khổng lồ ấy
| Đã triệt tiêu nhau rồi.
| Còn căn, còn số pi,
| Và bình phương trong đồi.
:::

Với đồng xu thì có thể đi bộ xuống đồi, vì ta biết công thức của từng cột. Nhưng vòng quay ghi 0, 0, 0, 1 và 4 thì không có công thức nào như vậy, và các cột của vòng quay cứ nhấp nhô như răng cưa. Ông quản chợ muốn so hai phân phối mà không phải mở chúng ra, như người ta so hai chiếc hộp khóa kín bằng cách đem cân. Có thứ gì để đặt lên cân không?

## Bí mật toán học

> **Định lý de Moivre và Laplace.** Gọi $S_n$ là số mặt ngửa trong $n$ lần gieo độc lập một đồng xu có $\mathbb P(\text{ngửa})=p$, trong đó $0<p<1$ và $q=1-p$. Đặt $x_k=\dfrac{k-np}{\sqrt{npq}}$.
>
> **Một cột.** Khi $n$ lớn, với mọi $k$ cách điểm giữa không quá một số độ lệch chuẩn cho trước:
>
> $$\mathbb P(S_n=k)\approx\frac1{\sqrt{npq}}\,\varphi(x_k),\qquad\varphi(x)=\frac1{\sqrt{2\pi}}e^{-x^2/2}.$$
>
> Thương của hai vế tiến tới 1.
>
> **Nhiều cột.** Với mọi $a<b$:
>
> $$\mathbb P\left(a\le\frac{S_n-np}{\sqrt{npq}}\le b\right)\ \to\ \int_a^b\varphi(x)\,dx.$$

Cách đọc các ký hiệu: $x_k$ là chỗ của số $k$ trên chiếc thước độ lệch chuẩn. Công thức thứ nhất cho biết cột ở $k$ cao bao nhiêu: bằng chiều cao của đường cong chuẩn chia cho độ lệch chuẩn, vì mỗi cột rộng một mặt ngửa mà thước thì đo bằng độ lệch chuẩn. Với đồng xu cân đối và $k=500$, ta được $\frac{1}{15{,}81}\cdot\frac1{\sqrt{2\pi}}=0{,}0252$, con số đã quen. Công thức thứ hai cộng các cột như cộng những tấm ván. Câu chuyện đã chỉ cách làm cho $p=\frac12$. Với $p$ khác, ta dùng công thức Stirling theo cùng một lối.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Con số dễ gặp nhất vẫn có xác suất nhỏ | Bốn mươi người chơi, một con ngỗng | Đừng trông chờ kết quả rơi đúng điểm giữa |
| Công thức Stirling | Những gã khổng lồ triệt tiêu nhau | Tính với những số mà không dải giấy nào chứa nổi |
| Các bước từ giữa đi xuống | 1, 3, 5, 7 ghép thành hình vuông | Thấy bình phương trong ngọn đồi từ đâu ra |
| Cột là tấm ván | 21 tấm ván từ 490 đến 510 | Đổi một tổng dài thành một diện tích |
| npq ít nhất là 10 | Đồng xu đứng trên cạnh | Biết khi nào không nên dùng ngọn đồi |

## Thử nghĩ xem

1. Gieo một trăm đồng xu. Xác suất có đúng 50 mặt ngửa khoảng bao nhiêu? Hãy dùng công thức cho một cột.
2. Phải gieo bao nhiêu đồng xu để xác suất rơi đúng điểm giữa chỉ còn bằng một nửa so với một nghìn đồng xu?
3. Một người làm vườn gieo 5000 hạt. Mỗi hạt mọc thành cây anh túc trắng với xác suất 0,001. Người ấy có nên dùng ngọn đồi cho số cây anh túc trắng không?

::: {.answers}
**Lời giải.** 1. Độ lệch chuẩn là $\sqrt{100\cdot\frac14}=5$, và ở điểm giữa đường cong cao $\frac1{\sqrt{2\pi}}=0{,}399$, nên xác suất khoảng $0{,}399/5=0{,}080$, tức là 12 hay 13 lần mới có một lần. Giá trị đúng là 0,0796. 2. Gấp bốn, tức 4000 đồng, vì độ lệch chuẩn nằm ở mẫu số và lớn theo căn bậc hai của số đồng xu. 3. Không. Ở đây $npq=5000\cdot0{,}001\cdot0{,}999$ chỉ khoảng 5, nhỏ hơn 10. Phân phối Poisson với trung bình 5 thì hợp hơn.
:::

## Ghi chú lịch sử

**Một câu hỏi và một người bạn.** Abraham de Moivre sống ở London bằng nghề dạy toán tại nhà, và dạy cả trong các quán cà phê. Đường cong chuẩn, với vai trò xấp xỉ các xác suất nhị thức, xuất hiện trong tập sách mỏng bằng tiếng Latin của ông năm 1733, mà nguồn dưới đây ghi là ngày 13 tháng 11. Về hằng số trong công thức cho giai thừa, ông nhường công cho người khác: ông kể mình đã dừng lại, cho đến khi "người bạn đáng kính và uyên bác James Stirling, người theo đuổi câu hỏi ấy sau tôi" tìm ra rằng đó là căn bậc hai của $2\pi$. Stirling cũng từng viết thư cho ông, chỉ ra các lỗi trong bảng lôgarit của giai thừa. Người ta kể rằng khi có ai hỏi về cuốn Principia, Newton bảo họ đến gặp de Moivre, vì "ông ấy biết những điều này rõ hơn tôi".

*Nguồn: J. J. O'Connor và E. F. Robertson, Abraham de Moivre, và James Stirling, MacTutor, Đại học St Andrews.*
