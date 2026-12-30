---
title: Đêm của sáu mươi hạt đậu
form: 2
quote: "Năm mươi chín hạt kia là quy luật tự nhiên. Còn tôi là Arthur."
by: "Hạt đậu tô đỏ"
---

Ông Arthur ở ngay trên quán trà bên quảng trường Đồng Hồ, trong một gian bếp có một ngọn đèn, một cái bàn và bốn chiếc đĩa nhỏ chẳng chiếc nào cùng bộ với chiếc nào. Tối nào ông cũng hỏi đồng xu xem có nấu canh không. Đã chín tối liền đồng xu bảo không, nên trên giá vẫn còn nguyên một túi đậu trắng, ngâm rồi lại phơi, trông có vẻ hơi dỗi.

"Ngay trên bàn này, mình có cách nào làm cho một thứ quên chỗ xuất phát không ạ?" cô bé Alice hỏi.

Ông Arthur xem đồng xu, và đồng xu đồng ý. Ông lấy ba chiếc đĩa đặt lên bàn, chiếc thứ tư nhờ Oliver cầm, rồi khêu đèn cho sáng. Họ ngồi đến sáng bạch. Trang này kể lại những việc họ đã làm, để bạn cũng làm được.

## Phòng thí nghiệm

### Thí nghiệm thứ nhất: những hạt đậu biết đi

Bạn cần $60$ hạt đậu trắng khô, một cây bút, ba chiếc đĩa nhỏ và một cái cốc. Chấm một chấm lên một mặt của mỗi hạt. Thế là hạt nào cũng thành đồng xu của chính mình. Tô đỏ một hạt, vì hạt này có vai riêng. (Hạt đỏ của ông Arthur cũng tên là Arthur. Ông ngả mũ chào hạt đậu.)

1. Đặt ba chiếc đĩa thành vòng, bỏ cả sáu mươi hạt vào đĩa thứ nhất.
2. Trút đậu của một đĩa vào cốc, lắc lên, đổ ra bàn. Hạt nào ngửa mặt có chấm thì về lại đĩa cũ. Hạt nào úp mặt có chấm xuống thì sang đĩa kế tiếp.
3. Làm xong cả ba đĩa rồi mới được gộp đậu lại. Như thế là một lượt. Đếm, ghi lại, rồi làm lượt sau.

Trước khi bắt đầu, hãy đoán. Sau tám lượt, mỗi đĩa có bao nhiêu hạt? Còn hạt đỏ thì ở đâu?

Câu thứ nhất do ma trận $P$ của ba quảng trường trả lời. Lời đáp nằm ở cột thứ hai. Cột thứ ba là kết quả của một buổi tối.

| Lượt | $P$ dự đoán | Một buổi tối | Hạt đỏ ở đĩa |
|---:|---|---|---:|
| 0 | 60; 0; 0 | 60; 0; 0 | 1 |
| 1 | 30; 30; 0 | 29; 31; 0 | 2 |
| 2 | 15; 30; 15 | 13; 31; 16 | 3 |
| 3 | 15; 22,5; 22,5 | 16; 21; 23 | 1 |
| 5 | 20,6; 18,8; 20,6 | 17; 22; 21 | 3 |
| 8 | 19,9; 20,2; 19,9 | 20; 20; 20 | 1 |
| 11 | 20,0; 20,0; 20,0 | 26; 23; 11 | 2 |

(Ở trang này máy tính gieo đậu thay người, bằng số ngẫu nhiên. Buổi tối của bạn sẽ ra những con số khác.)

![Hình 1. Ba chiếc đĩa sau 0, 1, 3 và 8 lượt. Hạt đỏ là một trong sáu mươi hạt.](figs/01-vi.svg)

Sau lượt thứ tám, đĩa nào cũng đúng hai mươi hạt. Oliver muốn dừng ở đó và đem lồng khung kính. Alice nhất định làm thêm một lượt, và ba đĩa thành $23$, $17$, $20$.

Vậy ba đống đậu không đứng im ở số $20$, chúng chỉ quanh quẩn gần đó. Với sáu mươi hạt, mỗi đống thường lệch ba bốn hạt, thỉnh thoảng lệch đến chín. Nếu số hạt nhiều gấp một trăm lần thì mỗi đống cũng to gấp một trăm lần, nhưng số hạt lệch chỉ gấp khoảng mười lần. Tính theo cỡ đống, độ lệch chỉ còn khoảng một phần mười so với trước. Phần lớn những hạt lạc sang bên này được bù bằng những hạt lạc sang bên kia. Vì thế tỉ lệ của ba đĩa ngày càng vững. $P$ biết các tỉ lệ ấy. Còn về hạt đỏ thì $P$ chẳng biết gì, và hạt đỏ cứ đi mãi đến lượt cuối cùng.

![Hình 2. Đĩa thứ nhất trong mười hai lượt. Đường liền là số P dự đoán, các chấm là buổi tối ấy, đường đứt nét ở mức 20.](figs/02-vi.svg)

Bây giờ hãy thử ba điều mà Oliver học được nhiều nhất. Bỏ tất cả đậu vào đĩa cuối rồi bắt đầu: sau sáu lượt, không ai nhận ra được nữa. Cho hạt nào cũng đi tiếp, ngửa hay úp cũng vậy: sáu mươi hạt chạy vòng quanh thành một đống và không bao giờ quên. Còn nếu đậu của bạn hay rơi về một mặt hơn mặt kia thì đừng vứt đi. Miễn là hạt nào cũng thế, lúc ở lúc đi, thì cuối cùng vẫn là hai mươi, hai mươi, hai mươi.

Sau đó cho mỗi đĩa một quy tắc khác nhau. Câu ông Arthur thích nhất là câu này. *Về lâu dài, Đài Phun Nước, tức là đĩa giữa, phải có một nửa số đậu. Đồng xu ở đó phải thế nào?* Đoán trước đã. Nếu bạn đọc trên màn hình, hãy bấm đổi các đồng xu cho đến khi chạm vạch đỏ. Nếu bạn đọc trên giấy, mấy dòng dưới hình chỉ cách tính.

::: {.play #three-squares}
![Hình 3. Ba quảng trường nối thành vòng. Mỗi nơi có đồng xu riêng, vạch đỏ nằm ở mức một nửa.](figs/03-vi.svg)

Làm trên giấy: nếu đồng xu của một quảng trường nói "ở lại" với xác suất $s$ thì mỗi lượt quảng trường ấy cho đi phần $1-s$ của đống mình có. Khi đã yên, ba dòng chảy bằng nhau. Vậy ba đống tỉ lệ với $\frac1{1-s_1}:\frac1{1-s_2}:\frac1{1-s_3}$. Hãy tìm những đồng xu để số ở giữa bằng tổng hai số kia. Nếu chỉ dùng các xác suất $0$, $\frac14$, $\frac12$ và $\frac34$ thì có đúng hai cách.
:::

### Thí nghiệm thứ hai: ngôi nhà ấm ở đầu phố

Bạn cần bút chì và giấy kẻ ô. Năm ngôi nhà đứng thành một hàng, hai nhà cạnh nhau có một ống nối. Nhà thứ nhất $100$ độ, bốn nhà kia $0$ độ. Mỗi lượt, một phần năm độ chênh giữa hai nhà cạnh nhau truyền qua ống nối. Các ống làm việc cùng một lúc, nên lúc nào cũng phải tính bằng các số của lượt trước.

| Lượt | Nhà 1 | Nhà 2 | Nhà 3 | Nhà 4 | Nhà 5 |
|---:|---:|---:|---:|---:|---:|
| 0 | 100 | 0 | 0 | 0 | 0 |
| 1 | 80 | 20 | 0 | 0 | 0 |
| 2 | 68 | 28 | 4 | 0 | 0 |
| 3 | 60 | 31,2 | 8 | 0,8 | 0 |
| 4 | 54,2 | 32,3 | 11,2 | 2,1 | 0,2 |
| 20 | 27,4 | 24,5 | 19,9 | 15,4 | 12,7 |

Hàng nào cộng lại cũng được $100$, nếu không kể phần làm tròn, và cuối cùng nhà nào cũng $20$ độ. Suốt ba lượt đầu, nhà 5 chưa thấy ấm chút nào. Như vậy không có gì sai. Mỗi lượt nhiệt chỉ qua được một ống, mà từ bếp lò tới chiếc giường cuối phố có bốn ống.

![Hình 4. Năm ngôi nhà sau 0, 4 và 20 lượt. Đường đứt nét ở mức 20 độ.](figs/04-vi.svg)

Phải $54$ lượt thì mọi nhà mới chênh nhau dưới một độ. Phố chỉ đủ tiền lắp thêm một ống. Nên lắp ở đâu? Oliver muốn nối nhà 1 với nhà 3, vì hơi nóng đang ở nhà 1. Bạn hãy tự tính trước khi xem bảng.

| Ống mới | Trị riêng thứ hai $\lambda_2$ của $L$ | Số lượt để mọi nhà chênh nhau dưới 1 độ |
|---|---:|---:|
| không có | 0,38 | 54 |
| 1 với 3 | 0,52 | 36 |
| 2 với 4 | 0,70 | 31 |
| 1 với 4 | 0,83 | 20 |
| 1 với 5 | 1,38 | 14 |

Ở phố này, ống tốt nhất nối hai nhà xa nhau nhất. Nhờ ống ấy dãy phố thành một vòng, và hai nhà bất kỳ cách nhau nhiều nhất hai ống. (Với bản đồ khác thì phải tính lại.) Số $\lambda_2$ là của truyện về những cây cầu, và ở đây do máy tính tính ra. Trong bảng này, $\lambda_2$ càng lớn thì càng ít lượt. Nhưng số ấy chỉ là lời mách, không phải đồng hồ: ống nối 2 với 5 là hình soi gương của ống nối 1 với 4, có cùng $\lambda_2$, vậy mà cần tới $26$ lượt, vì hơi nóng bắt đầu ở nhà 1.

### Thí nghiệm thứ ba: cái thìa và hai con số

Buộc một cái thìa vào sợi dây dài bằng cẳng tay, treo lên rồi đẩy nhẹ. Đếm hai thứ: trong mười giây thìa đung đưa mấy lượt, và sau mấy lượt thì chỉ còn đi xa bằng một nửa lúc đầu. Sau đó buộc thêm một tấm bưu thiếp vào thìa để thìa phải gạt không khí, rồi đếm lại. Thìa yên sớm hơn nhiều, nhưng trong mười giây số lượt đung đưa gần như không đổi.

Vậy một chuyển động đung đưa có hai con số gần như chẳng phụ thuộc nhau. Trong $\lambda=a\pm bi$, hai số ấy viết cạnh nhau. Vị trí của cái thìa là $e^{at}\cos bt$, ở đó $a$ cho biết thìa yên nhanh hay chậm, $b$ cho biết thìa lắc nhanh hay chậm. Trong truyện trước, $e^{\lambda t}$ là một điểm chạy vòng trong mặt phẳng. Vị trí của cái thìa là tọa độ thứ nhất của điểm ấy, còn tọa độ thứ hai là số đi kèm, $e^{at}\sin bt$. Trên màn hình, bạn đổi được từng số một bằng chiếc máy dưới đây. Trên giấy thì dùng giấy kẻ ô và mấy dòng dưới hình. *Hãy làm một ngọn đèn đung đưa ít nhất ba lượt trong mười giây đầu, và hết mười giây ấy thì độ lắc còn không quá một phần hai mươi.* Muốn được nửa sau của yêu cầu, phải đổi số nào trong hai số?

::: {.play #pushed-lamp}
![Hình 5. Ngọn đèn với a = −0,15 và b = 1,5. Bên trái là vị trí theo thời gian, bên phải là đường đi của điểm trong mặt phẳng. Sau mười giây, đường cong phải nằm trong dải xám, mỗi bên rộng một phần hai mươi.](figs/05-vi.svg)

Làm trên giấy: ba lượt trong mười giây nghĩa là $10b\ge3\cdot2\pi$, vậy $b$ ít nhất là $1{,}89$. Còn một phần hai mươi nghĩa là $e^{10a}\le\frac1{20}$, vậy $a$ nhiều nhất là $-0{,}30$. (Ngọn đèn trong hình chỉ được $2{,}4$ lượt và còn $22$ phần trăm, nên chưa đạt cả hai.) Bất đẳng thức thứ hai không có $b$. Và nếu $a$ lớn hơn $0$, dù chỉ một chút, thì chọn $b$ nào cũng vô ích.
:::

## Câu đố

1. Ở một thị trấn, trời chỉ có nắng hoặc mưa. Sau một ngày nắng, hôm sau lại nắng với xác suất $0{,}7$. Sau một ngày mưa, hôm sau lại mưa với xác suất $0{,}6$. Hãy điền hai số còn thiếu của ma trận. Về lâu dài, mỗi tuần có mấy ngày nắng?
2. Bà Clara rót nước $90$ và $30$ độ vào hai chiếc bình. Cuối cùng hai bình bao nhiêu độ? Có phải đợi lâu hơn so với $80$ và $20$ độ không?
3. Một con bọ cánh cứng đi trên bốn góc bàn. Mỗi phút con bọ men theo cạnh bàn sang một trong hai góc kế bên, góc nào thì do đồng xu chọn. Có trạng thái dừng không? Bắt đầu ở đâu cũng tiến tới đó chứ? Nếu thỉnh thoảng con bọ nghỉ một phút thì có gì khác?
4. An giới thiệu Bình. Bình giới thiệu Chi. Chi giới thiệu An và Bình. Không ai nhảy đi đâu. Ai nổi tiếng nhất, và trọng lượng của mỗi người là bao nhiêu?
5. Tấm bản đồ các đảo và cầu bị cháy mất. Trên mặt sau một chiếc phong bì còn ghi các trị riêng của ma trận $L$: $0;\ 0;\ 0;\ 2;\ 2$. Hãy vẽ lại bản đồ. (Tổng các trị riêng bằng tổng các số trên đường chéo chính.)
6. Bác Hobb có bốn số $-2$; $-0{,}5$; $0{,}5$ và $1{,}2$. Số nào làm cú đẩy tắt dần nếu đó là trị riêng cho tốc độ? Số nào, nếu là trị riêng cho từng bước?
7. Hệ $\mathbf x'=A\mathbf x$ có vector riêng $(1;\ 0)$ ứng với $-2$ và vector riêng $(0;\ 1)$ ứng với $-5$. Một lá trà xuất phát ở $(1;\ 1)$. Sau một giây lá trà ở đâu, và về giữa theo đường nào?
8. Tấm biển của một chiếc đồng hồ để trống, nghĩa là $A$ gồm toàn số $0$. Oliver bảo thế thì $e^{tA}$ cũng gồm toàn số $0$. Thật ra chiếc đồng hồ làm gì?
9. Ma trận đưa trà của bà Clara đến lúc 5 phút là $\begin{pmatrix}0{,}612&0{,}388\\0{,}388&0{,}612\end{pmatrix}$. Ông Arthur bảo ma trận này có thể là của ông. Ông nói có đúng không? Trạng thái dừng là gì?

::: {.answers}
**Lời giải.**

1. Mỗi cột có tổng bằng $1$, nên sau ngày nắng trời mưa với xác suất $0{,}3$, sau ngày mưa trời nắng với xác suất $0{,}4$. Khi đã yên, hai dòng chảy bằng nhau: $0{,}3$ phần nắng bằng $0{,}4$ phần mưa. Vậy nắng chiếm $\frac47$, mưa chiếm $\frac37$, mỗi tuần bốn ngày nắng.
2. Cả hai cuối cùng đều $60$ độ. Thời gian đợi như nhau, vì cả hai lần đều chênh $60$ độ, mà chỉ có độ chênh là phải tắt.
3. Trạng thái dừng là mỗi góc $\frac14$. Nhưng hãy tô bốn góc xen kẽ đen, trắng. Mỗi phút con bọ đổi màu, nên sau một số chẵn phút con bọ luôn ở màu lúc đầu, sau một số lẻ phút thì ở màu kia. Vì thế xác suất cứ nhảy qua nhảy lại, không yên được. Nếu thỉnh thoảng con bọ nghỉ, trật tự ấy bị phá, và bắt đầu ở đâu cũng tiến tới $\frac14$ mỗi góc.
4. Cho Chi nặng $2$. Chi chia $1$ cho An, $1$ cho Bình. An chuyển $1$ của mình cho Bình, nên Bình có $2$, và chuyển hết cho Chi. Thế là khớp. Tỉ lệ là $\frac15$, $\frac25$, $\frac25$: Bình và Chi nổi tiếng ngang nhau, dù Bình được hai người giới thiệu còn Chi chỉ một.
5. Năm trị riêng là năm đảo, ba số $0$ là ba phần rời nhau. Tổng là $4$, mà tổng này đếm mỗi cây cầu ở cả hai đầu, vậy có hai cây cầu. Bản đồ gồm hai cặp đảo, mỗi cặp một cây cầu, và một đảo đứng riêng.
6. Với tốc độ: $-2$ và $-0{,}5$, vì hai số ấy âm. Với từng bước: $-0{,}5$ và $0{,}5$, vì độ lớn của chúng nhỏ hơn $1$.
7. Lá trà ở $(e^{-2};\ e^{-5})\approx(0{,}135;\ 0{,}007)$. Phần thứ hai gần như đã hết, nên lá trà về giữa dọc theo đường của $(1;\ 0)$. Đến cuối, phần chậm hơn là phần dẫn đường.
8. $e^{tA}=I+0+0+\cdots=I$. Kim đứng nguyên, bất kể thời gian. Nếu $e^{tA}$ là ma trận $0$ thì kim nào cũng tụt vào tâm mặt đồng hồ.
9. Ông nói đúng. Không có số âm, mỗi cột có tổng bằng $1$, nên đó là một ma trận ngẫu nhiên không có số $0$ nào. Trạng thái dừng là $(\frac12;\ \frac12)$: về lâu dài mỗi bình giữ một nửa lượng nhiệt.

*Các đồng xu để Đài Phun Nước có một nửa.* Hai cách là $0;\ \frac12;\ 0$ với ba đống $1:2:1$, và $\frac12;\ \frac34;\ \frac12$ với ba đống $2:4:2$.
:::

## Sổ tay của cả chương

Gần bốn giờ sáng, Alice chép cả chương vào một trang giấy, ông Arthur cầm đèn soi.

| Truyện | Câu hỏi | Viết ra điều gì | Rồi sẽ ra sao | Cẩn thận |
|---|---|---|---|---|
| Đồng xu | Ông Arthur ở đâu? | Các xác suất, $\mathbf x_{k+1}=P\mathbf x_k$ | Tiến tới $\mathbf q$ với $P\mathbf q=\mathbf q$ | Phải có một lũy thừa của $P$ không còn số $0$ |
| Người nổi tiếng | Lời giới thiệu của ai đáng giá? | $G=\alpha M+(1-\alpha)\frac Jn$ | Sau một số lượt, các trọng lượng yên | Cho biết ai được giới thiệu, không phải ai giỏi |
| Những cây cầu | Bản đồ có dính liền không? | $L=D-A$ | Mỗi thành phần liên thông một mức | Đếm số $0$ trong các trị riêng, đừng đếm cầu |
| Bàn trà | Giữa hai tiếng tích tắc có gì? | Tốc độ, $\mathbf x'=A\mathbf x$ | Mỗi vector riêng tự chạy, với $e^{\lambda t}$ | Ma trận cho tốc độ, không cho trạng thái kế tiếp |
| Đồng hồ | Có một máy cho mọi điểm xuất phát không? | $e^{tA}=I+tA+\frac{t^2}2A^2+\cdots$ | Đưa mọi điểm xuất phát tới thời điểm $t$ | Không tính riêng từng số, và để ý thứ tự |
| Bác gác đêm | Thứ gì trở về yên? | Các trị riêng | Tốc độ thì $\operatorname{Re}\lambda<0$, từng bước thì $\lvert\lambda\rvert<1$ | Lúc đầu có thể vọt lên |

Dưới bảng, cô ghi điểm chung của cả sáu truyện. Nếu có đủ vector riêng, hãy tách điểm xuất phát theo chúng, để mỗi phần tự đi, rồi hỏi từng phần: ở lại, tắt đi hay lớn lên?

::: {.verse}
**Thành phố không bao giờ ngủ**

| Suốt đêm hạt đậu lang thang,
| Mà ba đống đậu dần ngang nhau rồi.
| Đẩy đèn, đèn lắc một hồi,
| Nhỏ đi, nhỏ nữa, rồi thôi, lặng dần.
| Điểm đầu đem tách từng phần,
| Phần thì tắt hẳn, phần ngần ngừ lâu.
| Phố này thức trọn đêm thâu,
| Phần nào ở lại, về sau vẫn còn?
:::

Trời sáng, đồng xu được hỏi về món canh, và lần này đồng xu bảo có. Năm mươi chín hạt đậu vào nồi. Hạt đỏ thì ông Arthur bỏ túi áo gi lê, vì chẳng ai lại đem nấu người trùng tên với mình.

## Cánh cửa tiếp theo

Chiều hôm sau, giáo sư Abel dẫn Alice và Oliver lên ngọn đồi sau thành phố. Trên đỉnh đồi có một ngọn tháp đá cổ. Tháp cao bao nhiêu thì không ai biết, vì cầu thang bên trong đã sập từ lâu, còn lũ cú trong tháp thì chưa ai hỏi.

Oliver đòi một sợi dây thật dài. Alice thì nhìn xuống đất: bóng tháp nằm phẳng lì trên cỏ, muốn đo chỉ việc đi dọc theo. Cô cắm thẳng một cái gậy xuống đất, rồi ngắm bóng của cái gậy.

Giáo sư rút trong túi ra một chiếc ê ke nhỏ bằng đồng, loại thợ mộc hay dùng, và đặt vào góc giữa cái gậy với mặt đất. Vừa khít. Ông bảo cái góc này đủ cho họ bận suốt một tuần, và dùng được cả ở những nơi chưa ai từng cắm cái gậy nào.

![Hình 6. Ngọn tháp, cái gậy và hai chiếc bóng. Ô vuông nhỏ đánh dấu góc vuông.](figs/06-vi.svg)

Dưới thành phố xa xa, đội kèn cứu hỏa đang tập, còn trong một ngôi nhà gần sông, lần đầu tiên sau nhiều năm bà Eleanor mở nắp đàn dương cầm để át tiếng trống. Trên đồi nghe được cả hai. Có lúc hai bên hòa vào nhau, có lúc chẳng dính dáng gì đến nhau. Alice nhìn chiếc ê ke trong tay giáo sư. Liệu có đo được góc giữa hai bản nhạc không?
