---
title: Ngăn nắp quá thì không phải may rủi
form: 2
quote: "May rủi muốn đi chơi bao lâu tùy thích, miễn là về nhà trước tiếng cồng."
by: "Nội quy khách sạn của ông Bodmur"
---

"Mười lần ngửa liền nhau," Oliver nói rồi đẩy tờ thứ nhất ra. "Làm gì có ai tung được như thế. Tờ này là bịa." Trên cả hai tờ, mặt ngửa là ô xanh, mặt sấp là ô nhạt, mỗi tờ có hai trăm ô vuông nhỏ. Tờ thứ nhất có $104$ mặt ngửa. Tờ thứ hai có đúng $100$, và không chỗ nào có quá bốn ô liền nhau giống nhau. Vị khách đem hai tờ giấy tới vừa khuấy trà vừa thề rằng cả hai đều do mình tung. Trước khi đọc tiếp, bạn hãy chọn tờ mà bạn tin.

![Hình 1. Mỗi tờ hai trăm lần tung, đọc theo từng hàng. Ô xanh là mặt ngửa. Khung cam đánh dấu mười mặt ngửa liền nhau, kéo từ cuối hàng này sang đầu hàng sau.](figs/01-vi.svg)

## Bốn ô

Một lần tung riêng lẻ không nói lên điều gì. Vì vậy Alice cắt mỗi tờ thành $100$ cặp: lần thứ nhất với lần thứ hai, lần thứ ba với lần thứ tư, cứ thế tiếp tục. Nếu đồng xu công bằng và các lần tung độc lập thì bốn loại cặp có xác suất như nhau, và mỗi loại dự kiến có $25$ cặp.

| Cặp | Tờ thứ nhất | Tờ thứ hai | Dự kiến |
|---|---:|---:|---:|
| ngửa, ngửa | 27 | 16 | 25 |
| ngửa, sấp | 27 | 34 | 25 |
| sấp, ngửa | 23 | 34 | 25 |
| sấp, sấp | 23 | 16 | 25 |

Chẳng ai được đúng $25$ cả bốn lần. Nhưng tính cả tờ thì lệch bao nhiêu? Các độ lệch cộng lại thì bằng $0$, nên ta lấy bình phương của chúng. Hơn nữa, lệch $9$ là nhiều khi dự kiến $25$, còn khi dự kiến $2500$ thì chẳng đáng nhắc đến. Tung nhiều gấp trăm lần thì độ lệch thường gặp lớn gấp mười, còn bình phương của nó lớn gấp trăm, đúng như số dự kiến. Vì thế mỗi bình phương được chia cho số dự kiến. Rồi ta cộng lại. Với tờ thứ hai, kết quả là

$$ \frac{9^2}{25}+\frac{9^2}{25}+\frac{9^2}{25}+\frac{9^2}{25}=12{,}96, $$

còn với tờ thứ nhất, nơi độ lệch nào cũng là $2$, thì chỉ có $0{,}64$.

## Bao nhiêu là nhiều?

Không có gì để so sánh thì $12{,}96$ chỉ là một con số. Một tờ tung thật thường được bao nhiêu? Ở mỗi ô, ta đếm $100$ phép thử độc lập với xác suất $\frac14$. Theo Chương 5, phương sai của một số đếm như vậy là $100\cdot\frac14\cdot\frac34=18{,}75$, và đó chính là trung bình của bình phương độ lệch. Chia cho $25$, ta được $\frac34$. Bốn ô cho $4\cdot\frac34=3$. Mỗi ô cho $1$ bớt đi xác suất của chính ô ấy, mà các xác suất cộng lại bằng $1$. Vì vậy trung bình kém số ô đúng một đơn vị.

Sau đó Alice để cái máy tung xu, số công bằng nào dưới một nửa thì tính là mặt ngửa. Cô lấy $200\,000$ số và làm thành $1000$ tờ. Các tổng của những tờ ấy có trung bình $2{,}89$. Phần lớn là nhỏ, một số lớn, và có $47$ tổng vượt quá $7{,}81$.

![Hình 2. Tổng của 1000 tờ tung thật. Các mũi tên chỉ vị trí hai tờ giấy của vị khách.](figs/02-vi.svg)

Số $7{,}81$ lấy từ một bảng trong sách của giáo sư. Với bốn ô, cứ $100$ tờ tung thật thì chừng $5$ tờ vượt quá số ấy, miễn là số dự kiến ở mỗi ô đủ lớn; ở đây ta đành tin. Còn một tổng lớn cỡ $12{,}96$ thì chỉ gặp ở chừng $5$ trong $1000$ tờ tung thật. Trong một nghìn tờ của Alice có hai tờ như thế.

Vậy chính tờ thứ hai mới là tờ mà may rủi không ưa viết. Thế thì tờ ấy là giả chăng? Tổng này không nói được điều đó. Nó chỉ cho biết một tờ tung thật ít khi lệch xa đến vậy. Ai vứt hết những tờ vượt quá $7{,}81$ thì cứ hai mươi tờ tung thật cũng vứt mất một tờ.

## Người bịa số sợ điều gì

Còn hai thứ nữa đếm được. Từ lần tung này sang lần tung sau, mặt đồng xu đổi hoặc không đổi. Có $199$ chỗ như vậy, chỗ nào cũng đổi với xác suất $\frac12$. Dự kiến có $99{,}5$ lần đổi, và độ lệch chuẩn là $\sqrt{199\cdot\frac14}=7{,}05$. Tờ thứ nhất có $99$ lần đổi. Tờ thứ hai có $125$ lần, dư ra hơn ba lần độ lệch chuẩn.

Thế còn mười mặt ngửa liền nhau? Trong $1000$ tờ tung thật, $962$ tờ có chuỗi từ sáu lần giống nhau trở lên. Không tờ nào có chuỗi dài nhất chỉ là bốn. Người bịa số cứ sau ba mặt ngửa là đâm lo, bèn cho một mặt sấp để giữ công bằng. Đồng xu thì không biết công bằng là gì, và cũng không nhớ lần tung vừa rồi.

![Hình 3. Chuỗi dài nhất gồm những lần tung giống nhau trên từng tờ trong 1000 tờ tung thật. Không tờ nào có chuỗi dài nhất là bốn.](figs/03-vi.svg)

Vị khách đặt thìa xuống. Tờ thứ nhất thì đúng là ông tung thật, ông kể, trên tấm thảm phòng số $4$. Nhưng sau đó đồng xu lăn vào gầm tủ, và tờ thứ hai ông viết trong bồn tắm, cố viết cho thật công bằng.

Đến đây chúng tôi cũng phải nói thật với bạn. Chỉ có vị khách trong truyện là tung xu. Tờ thứ nhất in ở đây lấy từ cái máy trong sảnh: đó là $200$ số đầu tiên của máy, với số khởi đầu $2100$. Một nghìn tờ của Alice bắt đầu từ số tiếp theo, để không lần tung nào bị tính hai lần.

::: {.verse}
**Tờ giấy bịa**

| Trong bồn tắm ngồi ghi ngửa sấp,
| Chia hai bên, chẳng thấp chẳng cao.
| Vừa ba lần ngửa nối nhau,
| Liền cho mặt sấp chen vào tức thì.
|
| Đồng xu thật biết chi mà tính,
| Mười mặt liền cứ dính một nơi.
| Ngửa hay sấp, cứ thế rơi,
| Quên luôn lần trước mình chơi mặt nào.
:::

## Tờ giấy hoàn hảo

Nửa giờ sau, vị khách trở lại với tờ thứ ba, vẻ mặt hài lòng. Lần này loại cặp nào cũng có đúng $25$. Tổng là $0$. Oliver định bắt tay ông.

Nhưng tung thật thì chừng một nghìn tờ mới có một tờ được tổng ấy; máy tính đã đếm đủ mọi trường hợp. Giá trị thông thường là chừng $3$ chứ không phải $0$, và dưới $0{,}35$ thì lại cũng chỉ có chừng $5$ trong $100$ tờ tung thật. Một tổng gần $0$ cho biết đã có người giúp một tay. Như vậy số đo này dùng được ở cả hai đầu: quá xa phân phối, và quá gần phân phối. Có điều phải nói trước là mình sẽ nhìn vào đầu nào. Xem tờ giấy xong rồi mới nói thì bao giờ cũng tìm ra được một điều kỳ lạ.

## Đợi trà thì khỏi chia ô

Còn thời gian đợi trà thì sao? Các khoảng đợi không nằm sẵn trong ô nào, mà nếu tự chia ô thì lại có thể cãi nhau xem nên cắt ở đâu. Vì vậy họ lấy cái cầu thang. Với $100$ số công bằng đầu tiên của cái máy, cầu thang lên thêm $0{,}01$ ở mỗi khoảng đợi, và bên cạnh là đường cong của phân phối, cho biết sau $x$ phút bao nhiêu phần khách đã có trà. Alice tìm chỗ hai đường cách xa nhau nhất rồi đo khoảng cách theo chiều thẳng đứng.

![Hình 4. Đường cong của trà và hai cầu thang, mỗi cầu thang 100 vị khách. Nét đậm chỉ khoảng cách lớn nhất.](figs/04-vi.svg)

Với những khoảng đợi đọc ngược từ đường cong, khoảng cách lớn nhất là $0{,}100$. Với những khoảng đợi của Oliver trong buổi tối trà đầu tiên, tức là hai mươi lần số công bằng, khoảng cách ấy là $0{,}161$. Sách của giáo sư cho phép đến $\frac{1{,}36}{\sqrt{100}}=0{,}136$, với cùng lời hứa như trước: chừng $95$ trong $100$ dãy số tốt nằm dưới mức này. Một mức ấy dùng chung cho mọi phân phối mà đường cong không có bước nhảy. Thật vậy, ở mỗi khoảng đợi ta đọc độ cao của đường cong thì lại được một số công bằng, như ở truyện thứ hai. Khoảng cách ta đo là hiệu của hai độ cao, nên vẫn như cũ. Rốt cuộc bao giờ ta cũng chỉ hỏi $100$ số công bằng nằm đều đến đâu giữa $0$ và $1$.

## Mười lăm tầng nhà

Vị khách đi tìm đồng xu của mình. Nhưng trong sảnh vẫn đứng đó một cái máy chẳng có chút may rủi nào, và chưa ai hỏi giấy tờ của cái máy ấy. "Trước hết ta thử một cái máy mà tôi đã biết," giáo sư Abel nói. Ông tìm thấy cái máy này dưới hầm. Máy nhân với $65\,539$, bánh xe có $2\,147\,483\,648$ răng, và phải bắt đầu bằng một số lẻ. Vậy họ lấy $2101$.

| Phép kiểm định | Mức cho phép | Máy dưới hầm | Máy của họ |
|---|---:|---:|---:|
| 1000 số trong 10 ô | 16,92 | 10,78 | 14,12 |
| 1000 cặp trong 100 ô | 123,2 | 100,4 | 82,0 |
| một tờ mới, 200 lần tung xu, 4 ô | 7,81 | 0,72 | 3,36 |

Máy qua được hết. Thế rồi giáo sư lấy ba số liền nhau và tính: chín lần số thứ nhất, trừ sáu lần số thứ hai, cộng số thứ ba.

| Ba số liền nhau | Chín lần số đầu | Sáu lần số giữa | Kết quả |
|---|---:|---:|---:|
| 0,0641; 0,3847; 0,7312 | 0,5771 | 2,3083 | $-1$ |
| 0,3847; 0,7312; 0,9248 | 3,4624 | 4,3872 | 0 |
| 0,7312; 0,9248; 0,9678 | 6,5808 | 5,5486 | 2 |
| 0,9248; 0,9678; 0,4839 | 8,3229 | 5,8068 | 3 |

Lần nào cũng ra số nguyên. Với số công bằng, chỉ chừng $2$ trong $100$ trường hợp kết quả này cách một số nguyên chưa đến $0{,}01$. Đây cũng không phải tình cờ. Bánh xe bắt đầu ở $2101$. Quay một lần, bánh xe dừng ở $137\,697\,439$, quay hai lần thì dừng ở $826\,165\,725$. Số này đúng bằng

$$ 6\cdot137\,697\,439-9\cdot2101. $$

Cứ như thế, từ hai vị trí liền trước ta tính được vị trí tiếp theo. Kết quả nhỏ hơn $0$ hoặc lớn hơn số răng của bánh xe thì ta cộng thêm hoặc bớt đi những vòng trọn. Lý do nằm trong một dòng: $65\,539\cdot65\,539=2\cdot2\,147\,483\,648+6\cdot65\,539-9$, và hai vòng trọn thì không tính. Đổi ra số công bằng, một vòng trọn là $1$. Vậy số thứ ba, trừ sáu lần số thứ hai, cộng chín lần số thứ nhất, là một số nguyên.

Vẽ ra thì điều đó có nghĩa gì? Nếu lấy ba số làm chiều dài, chiều rộng và chiều cao trong một cái hộp, thì các chấm phải lấp đầy hộp như tuyết bay trong không khí. Nhưng kết quả nằm giữa $-6$ và $10$, nên chỉ có thể là các số nguyên từ $-5$ đến $9$. Thế là có $15$ tầng nhà nằm nghiêng, và giữa các tầng thì cái hộp trống không.

![Hình 5. Bên trái là hai số liền nhau của cái máy cũ. Bên phải là ba số liền nhau nhìn từ bên cạnh: 15 tầng. Tầng nào cũng bắt đầu ở cạnh dưới, tại số nguyên của mình, từ $-5$ đến $9$.](figs/05-vi.svg)

"Còn máy của chúng ta ạ?" Oliver hỏi. Máy ấy không có những tầng này. Ngay buổi tối đầu tiên, họ đã thấy máy có những hoa văn khác, và chúng rất mịn. Một phép kiểm định chỉ hỏi được một câu. Ai qua được là chưa bị bắt quả tang ở câu ấy, mà chẳng ai hỏi hết được mọi câu. Cho nên điều gì chứng minh được thì ta chứng minh, phần còn lại thì ta kiểm định, và ta ghi rõ điều gì mới chỉ là giả sử.

## Con đường đã đi

![Hình 6. Từ hai tờ giấy đến một cái máy phải trả lời câu hỏi.](figs/06-vi.svg)

Tiếng cồng đã vang từ lâu. Trong sảnh có con chim trĩ, mấy cái ô che mưa và một cái máy chưa bao giờ được cầm một đồng xu. Suốt tám buổi tối, cái máy đã đóng vai trà, cọp, túi nước nóng và đĩa lót, và lần nào họ cũng ghi lại con số có thể sai đến đâu. "Ngày mai mọi người cứ dùng nhà bếp," ông Bodmur nói. "Đậu thật. Xu thật. Và ai đó làm ơn nhìn giúp vào gầm tủ."

## Bí mật toán học

Có $k$ ô với các xác suất $p_1,\dots,p_k$, số nào cũng lớn hơn $0$, và $n$ giá trị độc lập. Trong ô thứ $i$ ta đếm được $O_i$ giá trị, còn dự kiến có $E_i=n\,p_i$.

> **Có ô** (kiểm định khi bình phương, chi-square test): số đo
>
> $$ X^2=\frac{(O_1-E_1)^2}{E_1}+\dots+\frac{(O_k-E_k)^2}{E_k} $$
>
> có trung bình $k-1$.
>
> **Không cần ô** (kiểm định Kolmogorov-Smirnov): $D$ là khoảng cách lớn nhất theo chiều thẳng đứng giữa cầu thang của các giá trị và đường cong $F$ của phân phối. Với mọi phân phối không có bước nhảy, $D$ có cùng một phân phối.
>
> **Các mức:** khi $n$ lớn, chừng $5$ trong $100$ dãy số tốt vượt quá $7{,}81$ với $4$ ô, vượt quá $16{,}92$ với $10$ ô, và vượt quá $\frac{1{,}36}{\sqrt n}$ với $D$.

Hãy đọc $O$ là "đếm được" và $E$ là "dự kiến". Công thức trung bình này đúng với mọi $n$, vì ô thứ $i$ góp vào $\frac{n\,p_i(1-p_i)}{n\,p_i}=1-p_i$, và tất cả cộng lại là $k-1$. Các mức thì gần đúng nếu mỗi $E_i$ ít nhất chừng $5$. Ở đây ta đành tin các mức ấy, kể cả mức của $D$. Chúng dành cho một phân phối đã chọn trước khi nhìn số liệu. Nếu ta chỉnh phân phối cho khớp với chính các giá trị ấy rồi mới kiểm định, thì khoảng cách nhỏ đi và phải dùng những mức khác.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Bình phương độ lệch | Bốn ô, mỗi ô 25 | Đo xem một tờ giấy cách phân phối bao xa |
| Số ô bớt một | Trung bình 3 với bốn ô | Biết thế nào là thông thường |
| Ngăn nắp quá | Tờ viết trong bồn tắm và tờ hoàn hảo | Dè chừng cả hai đầu |
| Khoảng cách lớn nhất | Cầu thang bên cạnh đường cong | Kiểm định các khoảng đợi mà không cần ô |
| Mười lăm tầng nhà | Cái máy dưới hầm | Nhớ rằng qua được kiểm định chưa phải là chứng minh |

## Thử nghĩ xem

1. Một con xúc xắc được gieo $60$ lần, sáu số hiện ra $8$, $12$, $9$, $11$, $14$ và $6$ lần. $X^2$ bằng bao nhiêu, và ta dự kiến bao nhiêu? Với sáu ô, mức cho phép là $11{,}07$.
2. Trong $1000$ tờ giấy có $100$ tờ bịa, và giả sử phép kiểm định bắt được hết các tờ ấy. Với các tờ tung thật, cứ $100$ tờ thì bị bắt nhầm $5$ tờ. Oliver nói: "Tờ nào bị bắt thì chắc $95$ phần trăm là bịa." Đúng ra là bao nhiêu?
3. Với $10\,000$ số trong mười ô, cái máy dưới hầm được $18{,}19$; với $100\,000$ số thì được $11{,}56$. Oliver muốn vứt cái máy vì con số $18{,}19$. Đó có phải lý do tốt nhất của cậu không?

::: {.answers}
**Lời giải.** 1. Mỗi ô dự kiến $10$ lần. $X^2=\frac{4+4+1+1+16+16}{10}=4{,}2$, còn trung bình là $5$. Con xúc xắc không có gì đáng ngờ. 2. Trong $900$ tờ tung thật có chừng $45$ tờ bị bắt nhầm, vậy tất cả có $145$ tờ bị bắt, và phần tờ bịa trong số đó là $\frac{100}{145}=0{,}69$. Con số $5$ phần trăm nói về các tờ tung thật, không nói về các tờ bị bắt. Đó chính là câu hỏi của Chương 2. 3. Không. Với một cái máy tốt, cứ hai mươi trường hợp cũng có một trường hợp vượt mức, và khi lấy thêm số thì chỗ vượt ấy không còn nữa. Mười lăm tầng nhà là lý do tốt hơn, vì dãy nào cũng có chúng và ta chứng minh được.
:::

## Ghi chú lịch sử

**Đậu của vị tu sĩ.** Năm 1866, Gregor Mendel công bố các thí nghiệm với đậu trong vườn, nhờ đó ông tìm ra các định luật di truyền. Năm 1936, nhà thống kê Ronald Fisher lấy những con số ấy và cộng các bình phương độ lệch của mọi thí nghiệm. Ông dự kiến chừng $84$ mà chỉ được $41{,}6$. Nếu chỉ do may rủi thì kết quả tốt đến thế hoặc hơn thế chỉ gặp chừng $7$ lần trong $100\,000$. Fisher ngờ rằng có một người phụ việc biết quá rõ người ta mong đợi điều gì. Cuộc tranh cãi kéo dài rất lâu. Năm 2010, hai nhà thống kê ở Lisboa chỉ ra rằng không nhất thiết phải có ai gian lận: chỉ cần giả sử một số thí nghiệm khớp kém đã được làm lại lần nữa, và kết quả tốt hơn được giữ.

*Nguồn: Ana M. Pires và João A. Branco, A Statistical Model to Explain the Mendel-Fisher Controversy, Statistical Science 25 (4), 2010, trang 545 đến 565, arxiv.org.*

**Cái máy dưới hầm.** Cái máy ấy tên là RANDU, đi kèm với những máy tính lớn của thập niên 1960. Người ta chọn số nhân ấy vì $65\,539$ bằng $2^{16}+3$, khiến phép nhân trở nên đơn giản với một cái máy đếm theo cơ số hai. Năm 1988, Stephen Park và Keith Miller viết rằng RANDU là một sai lầm, và dẫn lời Donald Knuth, người gọi cái máy này là "thật sự kinh khủng". Họ còn cho biết sách giáo khoa những năm 1980 vẫn khuyên dùng.

*Nguồn: Stephen K. Park và Keith W. Miller, Random Number Generators: Good Ones Are Hard to Find, Communications of the ACM 31 (10), 1988, trang 1192 đến 1201.*
