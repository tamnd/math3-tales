---
title: Tấm ván được uốn cong
form: 2
quote: "Tính tôi vốn thẳng. Từ ngày gặp ngọn núi mới đâm ra cong."
by: "Một tấm ván, sau một tuần trên đỉnh núi"
---

Đặt một tấm ván lên đỉnh núi tròn, rồi đặt một con mèo lên tấm ván, thế là con mèo ngắm được cả bốn phương mà chẳng phải nhấc chân. Oliver vác tấm ván lên để làm ghế ngồi. Ván chỉ chạm núi ở một điểm, nên khi mèo Euclid ngồi vào một đầu, ván bắt đầu xoay như kim la bàn. Euclid nhìn phía đông, phía nam, phía tây với cùng một vẻ mặt thản nhiên. Đến khi phía bắc đi qua lần thứ hai thì mèo nhắm mắt lại.

Đóng đinh cũng chẳng ích gì, vì dưới hai đầu ván có gì đâu mà đóng. Alice nằm xuống tuyết, ghé mắt nhìn vào gầm ván. Sát chỗ giữa, cô bé không thấy khe hở nào. Càng ra phía đầu, khe càng rộng, lúc đầu lọt một bàn tay, sau lọt cả chiếc ủng.

Bác canh tuyết cũng có một nỗi lo giống thế, nhưng lớn hơn. Ở chỗ cách đỉnh 100 mét về đông và 100 mét về bắc, bác muốn dựng một cây cọc có sơn đúng độ cao của chỗ ấy. Trời đang sương mù, bác không ra đó đo được. Trong tay bác chỉ có cái cột biển trên đỉnh. Từ những con số ở một chỗ, có biết được chỗ khác cao bao nhiêu không?

## Tấm ván phẳng nói gì

Trên bản đồ lớn của nhà gỗ, người ta tính bằng kilômét. Đỉnh núi nằm ở $(1;\ 1)$ và cao 1600 mét. Tấm biển ghi độ dốc về đông là 0, độ dốc về bắc cũng là 0. Vậy tấm ván phẳng đặt khít ở đó, tức mặt phẳng tiếp xúc của Chương 4, nằm ngang. Với chỗ $(1{,}1;\ 1{,}1)$, tấm ván ấy báo 1600.

Mùa hè, lúc quang mây, bác canh tuyết đã đo cả ngọn núi. Từ đỉnh đi về đông $u$ kilômét, về bắc $v$ kilômét thì độ cao là

$$1600-300(u^2+v^2)-100(u^3+v^3).$$

Ta chỉ nhìn công thức này để xem người khác đoán khéo đến đâu. Với $u=v=0{,}1$, công thức cho $1600-6-0{,}2=1593{,}8$.

| Bước về đông và về bắc | Độ cao thật | Ván phẳng | Ván cao quá |
|---|---:|---:|---:|
| 200 m | 1574,4 | 1600 | 25,6 m |
| 100 m | 1593,8 | 1600 | 6,2 m |
| 50 m | 1598,475 | 1600 | 1,525 m |

Giảm bước đi một nửa thì sai số nhỏ đi khoảng bốn lần. Vậy sai số thay đổi theo bình phương của bước đi. Bước nhỏ thì sai số nhỏ, nhưng lần nào cũng có sai số, và lần nào cũng lệch về một phía. Ở bên dưới, mặt núi cong xuống, rời khỏi tấm ván. Cong bao nhiêu thì cột biển biết, vì trên đó có bốn số bé: độ cong về đông $-600$, độ cong về bắc $-600$, và hai số 0 là hai đạo hàm hỗn hợp. Cho đến giờ chưa ai dùng tới chúng.

## Một nửa của con số cuối đường

Oliver biết ngay phải làm gì. Độ cong về đông là $-600$, nên đi được một phần mười kilômét thì độ dốc là $-600\cdot0{,}1=-60$ mét cho mỗi kilômét. Với độ dốc ấy, đi một phần mười kilômét là xuống 6 mét. Về bắc cũng thế. Vậy chỗ dựng cọc cao $1600-12=1588$.

Lần này lại thấp quá, và sai gần bằng lần ván phẳng cao quá. Cậu đã lấy độ dốc ở cuối đường mà tính cho cả quãng đường. Lúc đầu độ dốc là 0. Dọc đường, độ dốc thay đổi đều đặn, nên tính trung bình thì chỉ bằng một nửa độ dốc ở cuối.

![Hình 1. Độ dốc trên đường đi khi độ cong là b. Độ dốc đi đều từ 0 đến bt. Mức lên là diện tích dưới đường ấy, bằng nửa hình chữ nhật.](figs/01-vi.svg)

Nói chung, với độ cong $b$, đi được quãng $t$ thì độ dốc là $bt$. Trung bình trên cả quãng là $\frac{bt}{2}$, nên đi hết quãng $t$ ta lên $\frac{bt}{2}\cdot t$. Vậy phần lên do độ cong là

$$\frac12\,b\,t^2.$$

Với cây cọc, phần ấy là $\frac12\cdot(-600)\cdot0{,}1^2=-3$ mét về phía đông, và cũng chừng ấy về phía bắc. Cộng lại ta được $1600-3-3=1594$. Độ cao thật là 1593,8. Đứng yên ở một chỗ, Alice đã nói ra độ cao của một chỗ cách đó khoảng 140 mét mà chỉ sai 20 xentimét.

![Hình 2. Mặt cắt ngọn núi từ đỉnh về phía đông bắc. Màu xanh là ván phẳng, màu cam là ván cong. Chiều cao được vẽ phóng lên bốn lần.](figs/02-vi.svg)

## Đi vòng qua góc

Trên đỉnh, hai số hỗn hợp bằng 0, nên ta cứ tính về đông rồi tính về bắc, không phải nghĩ gì thêm. Ở cái cột đầu tiên của bác canh tuyết thì khác. Đó là chỗ $(1;\ 2)$ trên sườn $x^3y+y^2$, nơi bác đo đường bằng dây 100 mét. Ở đó hai độ dốc là 6 và 5, hai độ cong là 12 và 2, còn đạo hàm hỗn hợp là 3.

Alice đi về đông một quãng $h$, rồi về bắc một quãng $k$. Quãng thứ nhất bắt đầu với độ dốc 6 và có độ cong 12, nên lên $6h+\frac12\cdot12\,h^2$. Đến góc rẽ, cô định dùng độ dốc về bắc. Nhưng ở đây độ dốc ấy không còn là 5. Cứ đi về đông một dây, độ dốc về bắc tăng 3, nên bây giờ nó là $5+3h$. Quãng thứ hai lên $(5+3h)k+\frac12\cdot2\,k^2$.

Với $h=0{,}1$ và $k=0{,}2$, hai quãng lên $0{,}66$ và $1{,}10$, tổng cộng $1{,}76$. Ván phẳng báo $1{,}6$, còn theo công thức của sườn núi thì mức lên thật là $1{,}7682$.

![Hình 3. Đường đi vòng qua góc trên bản đồ. Ở góc rẽ, độ dốc về bắc không còn là 5 mà là 5,3. Đó là phần việc của đạo hàm hỗn hợp.](figs/03-vi.svg)

Viết chữ thay cho số, ta đọc được mỗi con số trên cột biển dùng để làm gì:

$$\begin{gathered}f_x h+f_y k\\{}+\tfrac12f_{xx}h^2+f_{xy}\,hk+\tfrac12f_{yy}k^2.\end{gathered}$$

Số hạng hỗn hợp không có một phần hai, trông hơi lệch. Nhưng trên cột có hai số hỗn hợp, $f_{xy}$ và $f_{yx}$, và theo định lý Schwarz ở mục 6.2 thì chúng bằng nhau. Cho mỗi số một nửa phần ấy thì cả bốn số bé đều được đối xử như nhau. Vì vậy công thức thường được viết là

$$\begin{gathered}T_2(h,k)=f+f_xh+f_yk\\{}+\tfrac12\left(f_{xx}h^2+2f_{xy}hk+f_{yy}k^2\right).\end{gathered}$$

Đó là **đa thức Taylor bậc 2** của $f$ tại chỗ đã chọn: trước hết là độ cao ở đó, rồi đến tấm ván phẳng, rồi đến phần cong. Mọi đạo hàm đều lấy tại đúng một chỗ này, chỉ có $h$ và $k$ thay đổi. Đồ thị của đa thức ấy là tấm ván cong. Ván cong có cùng độ cao, cùng hai độ dốc và cùng bốn số bé với mặt đất.

## Ván cong tốt đến đâu?

Ván cong không đúng tuyệt đối, vì ta đã coi độ cong là như nhau suốt quãng đường. Thật ra độ cong cũng thay đổi. Giả sử trên đường đi, các số bé chỉ lệch với số trên cột nhiều nhất là $d$. Khi ấy đi được quãng $t$, độ dốc sai nhiều nhất là $dt$, và theo đúng hình tam giác lúc nãy, mức lên sai nhiều nhất là $\frac12dt^2$. Gộp cả hai quãng và góc rẽ, sai số nhiều nhất là $\frac12d\,(h+k)^2$.

Nếu mặt đất thuộc lớp $C^2$ của mục 6.3 thì các đạo hàm cấp hai không nhảy. Vì thế bước đi càng ngắn, $d$ càng tiến về 0. Đó là lời hứa của tấm ván cong: sai số nhỏ cả khi đem so với bình phương của bước đi. Ván phẳng chỉ dám hứa rằng sai số nhỏ khi so với chính bước đi.

| Bước về đông và về bắc | Ván phẳng sai | Ván cong sai |
|---|---:|---:|
| 200 m | 25,6 m | 1,6 m |
| 100 m | 6,2 m | 0,2 m |
| 50 m | 1,525 m | 0,025 m |

Ở cột cuối của bảng, cứ giảm bước đi một nửa thì sai số còn nhỏ đi tới tám lần. Cũng có một công thức đúng tuyệt đối. Trên đường thẳng từ đỉnh đến cây cọc, độ cong đổi dần từ $-600$ đến $-660$. Nếu lấy số liệu ở đúng chỗ thích hợp trên đường, nơi độ cong là $-620$, thì công thức cho $1600-3{,}1-3{,}1=1593{,}8$, không sai chút nào. Chỗ như thế bao giờ cũng có. Dùng độ cong nhỏ nhất trên đường thì mức lên bị thiếu hoặc vừa đủ, dùng độ cong lớn nhất thì thừa hoặc vừa đủ, mà độ cong không nhảy nên nhận mọi giá trị ở giữa. Phần ván cong còn thiếu so với mặt đất thật gọi là **phần dư Taylor**.

## Nơi không tấm ván nào nằm yên

Đường xe trượt đầu tiên của Oliver ở mục 6.3 nằm ngang cho đến chỗ nối, sau đó cao lên theo $\frac{x^2}{4}$. Ở chỗ nối, bàn tay không thấy gì, ván trượt cũng không. Nhưng muốn có tấm ván cong thì lấy độ cong bao nhiêu? Lấy 0 thì bên trái khít, còn bên phải sai một phần tư bình phương của bước đi. Lấy $\frac12$ thì ngược lại. Lấy số nào ở giữa thì sai cả hai bên. Ở đó đường xe trượt không thuộc $C^2$, và không đa thức bậc 2 nào giữ được lời hứa.

![Hình 4. Chỗ nối của đường xe trượt. Tấm ván có độ cong 0 chỉ đúng ở bên trái, tấm ván có độ cong một phần hai chỉ đúng ở bên phải.](figs/04-vi.svg)

Giới hạn thứ hai là khoảng cách. Tấm ván cong ở đỉnh không biết gì về phần còn lại của ngọn núi. Từ đỉnh đi về tây hai kilômét và về nam hai kilômét, ta đến một chỗ trũng cao 800 mét so với mặt biển. Với chỗ ấy, tấm ván báo $1600-1200-1200=-800$. Chỗ trũng cao hơn mặt biển bao nhiêu thì ở đó tấm ván chìm dưới mặt biển bấy nhiêu. Lời hứa chỉ nói về những bước nhỏ dần, không nói gì về một chuyến đi dài.

![Hình 5. Toàn bộ mặt cắt từ chỗ trũng đến đỉnh và quá đỉnh một quãng. Ván cong tốt ở gần đỉnh, rồi lặn xuống dưới mặt biển.](figs/05-vi.svg)

## Nhìn độ cong biết được gì

Ở nơi cả hai độ dốc bằng 0, ván phẳng nằm ngang và chẳng cho ai biết điều gì. Khi ấy thứ đầu tiên ta nhìn thấy là độ cong. Trên đỉnh núi, hai độ cong đều âm, và tấm ván là một chiếc mũ. Ở chỗ trũng, hai độ cong đều là 600, và tấm ván là một cái bát. Trên đèo ở $(1;\ -1)$, một độ cong là $-600$, độ cong kia là $600$. Ở đó tấm ván xuống thấp dần về đông và về tây, lên cao dần về bắc và về nam, giống như yên ngựa.

![Hình 6. Ba chỗ có độ dốc 0 và ba tấm ván cong: chiếc mũ trên đỉnh, cái bát ở chỗ trũng và yên ngựa trên đèo.](figs/06-vi.svg)

Ván cong còn giúp được cả khi chẳng có ngọn núi nào. Tại $(0;\ 0)$, hàm số $e^x\cos y$ có giá trị 1, hai độ dốc 1 và 0, hai độ cong 1 và $-1$, đạo hàm hỗn hợp 0. Vậy ở gần đó hàm số xấp xỉ

$$1+x+\tfrac12\left(x^2-y^2\right).$$

Tại $(0{,}1;\ 0{,}2)$, ta được $1+0{,}1+0{,}005-0{,}02=1{,}085$, tính nhẩm cũng ra. Ván phẳng báo 1,1, còn giá trị của hàm số là khoảng $1{,}08314$, số này lấy từ nơi khác đã tính sẵn. Bằng cách ấy, ta thay một hàm số khó bằng một hàm số chỉ gồm tổng và tích, miễn là đứng ở gần.

## Con đường đã đi

![Hình 7. Từ một tấm ván quay tròn đến một tấm ván nằm khít. Một phần hai đến từ hình tam giác, số hạng hỗn hợp đến từ góc rẽ.](figs/07-vi.svg)

Bác canh tuyết gác tấm ván lên miệng nồi canh một tiếng đồng hồ. Hơi nước làm gỗ mềm ra, bác tì ván vào đầu gối mà uốn cho đến khi độ cong là $-600$. Lúc sương tan, bác thấy con số 1594 trên cọc cao hơn thật 20 xentimét và bảo thế là dùng được rồi. Tấm ván nằm trên đỉnh như thể mọc ra từ đó. Euclid ngồi lên, đợi phía nam đi tới, đợi mãi rồi thất vọng bước xuống.

::: {.verse}
**Mèo và tấm ván**

| Ván bằng đặt đỉnh núi tròn,
| Chạm nhau một điểm cỏn con, xoay hoài.
| Mèo ngồi ngắm khắp trong ngoài,
| Đông tây nam bắc, chẳng ai phải mời.
| Hơi canh uốn ván một hồi,
| Ván nằm khít đỉnh, mèo thôi quay vòng.
| Bước xa, ván cứ cong cong,
| Chui qua lòng đất, núi không đi cùng.
| Thuộc lòng một chỗ mà dùng,
| Quanh đây thì đúng, ung dung mà ngồi.
:::

Nhưng vẫn còn sai 20 xentimét, và Oliver không chịu cho qua. Độ cong cũng thay đổi, thế thì tấm ván sau phải biết cả chuyện đó. Cậu bắt đầu ghi: $f_{xx}$ thay đổi thế nào khi đi về đông, $f_{xx}$ thay đổi thế nào khi đi về bắc, $f_{xy}$ thay đổi thế nào khi đi về đông, và chẳng mấy chốc phải lấy tờ giấy thứ hai. Có thật là cần thêm tám số hạng, rồi sau đó mười sáu số hạng nữa không? Ngần ấy chữ cái thì ai giữ cho khỏi lộn xộn?

## Bí mật toán học

> Cho hàm số $f$ thuộc lớp $C^2$ ở gần điểm $(a;\ b)$. Đạo hàm nào không ghi chú gì thêm thì lấy tại $(a;\ b)$.
>
> **Đa thức Taylor bậc 2** của $f$ tại $(a;\ b)$ là
>
> $$\begin{gathered}T_2(h,k)=f+f_xh+f_yk\\{}+\tfrac12\left(f_{xx}h^2+2f_{xy}hk+f_{yy}k^2\right).\end{gathered}$$
>
> **Lời hứa.** Khi $(h;\ k)$ tiến về $(0;\ 0)$ thì
>
> $$\frac{f(a+h,b+k)-T_2(h,k)}{h^2+k^2}\to0.$$
>
> **Dạng đúng tuyệt đối.** Nếu đoạn thẳng từ $(a;\ b)$ đến $(a+h;\ b+k)$ nằm trong miền mà ở đó $f$ thuộc lớp $C^2$, thì trên đoạn ấy có một điểm $c$ sao cho
>
> $$\begin{gathered}f(a+h,b+k)=f+f_xh+f_yk\\{}+\tfrac12\left(f_{xx}(c)h^2+2f_{xy}(c)hk+f_{yy}(c)k^2\right).\end{gathered}$$
>
> Với nhiều biến hơn, ta viết bước đi thành cột $\mathbf h$ và viết các đạo hàm cấp hai thành ma trận Hesse $H$. Khi ấy phần cuối là $\tfrac12\,\mathbf h^{\mathsf T}H\,\mathbf h$.

Cách đọc các ký hiệu: $T_2$ là độ cao của tấm ván cong, số 2 nhỏ là bậc. $h$ và $k$ là hai bước về đông và về bắc. $f_{xx}(c)$ là độ cong tại điểm $c$. $\mathbf h^{\mathsf T}$ là cột $\mathbf h$ viết thành hàng. Với hai biến, $\mathbf h^{\mathsf T}H\,\mathbf h$ chính là biểu thức trong ngoặc ở trên.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Ván phẳng sai theo bình phương | Tấm ván xoay tròn trên đỉnh | Thấy rằng chỉ có độ dốc thì chưa đủ |
| Một phần hai | Hình tam giác dưới đường độ dốc | Hiểu $\frac12bt^2$ |
| Số hạng hỗn hợp | Đến góc rẽ, độ dốc đã khác | Những bước không đi thẳng về đông, tây, nam hoặc bắc |
| Đa thức Taylor bậc 2 | Tấm ván trên nồi canh | Từ một chỗ tính ra giá trị ở gần |
| Sai số | 1,6 m, rồi 0,2 m, rồi 0,025 m | Biết tin tấm ván được đến đâu |
| Giới hạn | Chỗ nối, và tấm ván dưới mặt biển | Nhớ đòi lớp $C^2$ và đứng ở gần |
| Mũ, bát, yên ngựa | Ba tấm ván không có độ dốc | Nhận ra đỉnh, chỗ trũng và đèo |

## Thử nghĩ xem

1. Tìm đa thức Taylor bậc 2 của $\sin(x+2y)$ tại $(0;\ 0)$. Độ cong đi đâu mất?
2. Với $x^2y$ tại $(1;\ 1)$, ta có $f=1$, $f_x=2$, $f_y=1$, $f_{xx}=2$, $f_{xy}=2$ và $f_{yy}=0$. Ván cong báo bao nhiêu cho bước $(0{,}1;\ 0{,}2)$, và sai bao nhiêu?
3. Oliver uốn ván cho chỗ trũng ở $(-1;\ -1)$ rồi lại vác nhầm lên đỉnh. Euclid thấy có gì khác?

::: {.answers}
**Lời giải.** 1. Tại $(0;\ 0)$, hai độ dốc là 1 và 2. Mỗi đạo hàm cấp hai là một số nhân với $-\sin0$, nên đều bằng 0. Đa thức là $x+2y$: ở đây ván phẳng cũng chính là ván cong. 2. Ván báo $1+0{,}2+0{,}2+\frac12(0{,}02+2\cdot2\cdot0{,}02+0)=1{,}45$. Giá trị thật là $1{,}1^2\cdot1{,}2=1{,}452$, nên ván sai 0,002. 3. Ván có độ cong 600 chứ không phải $-600$, nên hai đầu vểnh lên. Ván chỉ chạm đỉnh ở một điểm và lại xoay. Euclid rất hài lòng.
:::

## Ghi chú lịch sử

**Hai người trong quán cà phê.** Ngày 26 tháng 7 năm 1712, Brook Taylor viết thư cho John Machin kể về một phát hiện. Ông nói mình nảy ra ý ấy nhờ một câu Machin nói ở quán cà phê Child. Năm 1715, kết quả được in trong một cuốn sách của Taylor. Trước ông đã có những người tìm ra các dạng khác của kết quả này, trong đó có James Gregory, Newton, Leibniz và Johann Bernoulli. Mãi đến năm 1772, khi Lagrange chỉ ra, người ta mới thấy nó quan trọng đến mức nào. Lúc ấy, điều cho phép ta đứng ở một chỗ, nhờ các đạo hàm mà biết cả vùng xung quanh, đã nằm trên giấy in được 57 năm.

*Nguồn: J. J. O'Connor và E. F. Robertson, "Brook Taylor", MacTutor.*
