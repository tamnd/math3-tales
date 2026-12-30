---
title: Xưởng mộc của bác Hollakarr
form: 2
quote: "Dùng phấn xong, xin trả lại nguyên viên."
by: "Tấm bảng ở mặt trong cửa xưởng mộc"
---

Chìa khóa xoay hai vòng, cửa mở, và mùi keo dán ùa ra. Trên bàn thợ có sợi dây. Hai bạn đã cuộn nó lại, và mèo Euclid đã làm nó rối tung. Bên cạnh là một tập giấy vuông, mấy đồng tiền của làng và một tờ giấy ghi việc bằng chữ của bác Hollakarr: "Quét nhà. Cho mèo ăn. Sàn cho căn phòng nhỏ, viền nhiều bằng ruột???" Bác đang ở trên mái nhà kho và phải đến bữa tối mới về. Ai có chìa khóa thì cứ việc thử.

## Phòng thí nghiệm

### 1. Tám sợi dây

Bác Hollakarr đã vẽ lên mặt bàn một đường tròn bán kính $1$ và đóng một cái đinh ở đầu bên trái, tại điểm $(-1;0)$. Từ đó kéo ra một sợi dây. Giả sử cứ sang phải hai bước thì dây lên cao một bước, nghĩa là độ dốc của nó bằng $\frac12$. Dây gặp lại đường tròn ở $(\frac35;\frac45)$, và ta đóng cái đinh thứ hai ở đó. Nhân hai số ấy với $5$, ta được một cái khung quen thuộc: $3,4,5$. Hai cạnh góc vuông là đoạn sang phải và đoạn lên cao, còn cạnh huyền là bán kính.

Vậy mỗi sợi dây có độ dốc là phân số cho một cái đinh, và mỗi cái đinh cho một cái khung. Đây là tám độ dốc. Trước khi kéo dây, bạn hãy đoán xem sẽ có bao nhiêu khung khác nhau. Khung $4,3,5$ chỉ là khung $3,4,5$ lật lại, nên hai khung ấy tính là một.

::: {.play #string-and-frame}
![](figs/01-vi.svg)

**Tám sợi dây cho bao nhiêu khung khác nhau?** Hãy nói to số bạn đoán rồi chọn nó. Sau đó kéo lần lượt từng sợi.

Trên giấy thì chơi thế này. Lấy các độ dốc $\frac12,\frac13,\frac23,\frac15,\frac14,\frac35,\frac34,\frac17$. Viết độ dốc thành $\frac nm$ rồi tính $m^2-n^2$, $2mn$ và $m^2+n^2$. Nếu ba số có ước chung thì chia đi. Ghi cái khung lại, và đánh dấu nếu khung ấy đã gặp rồi.
:::

Kết quả như sau. Đoán xong hãy đọc.

| Độ dốc | Đinh | Độ dốc ghép đôi | Đinh của độ dốc ấy | Khung chung |
|---:|---|---:|---|---|
| $\frac12$ | $(\frac35;\frac45)$ | $\frac13$ | $(\frac45;\frac35)$ | $3,4,5$ |
| $\frac23$ | $(\frac5{13};\frac{12}{13})$ | $\frac15$ | $(\frac{12}{13};\frac5{13})$ | $5,12,13$ |
| $\frac14$ | $(\frac{15}{17};\frac8{17})$ | $\frac35$ | $(\frac8{17};\frac{15}{17})$ | $8,15,17$ |
| $\frac34$ | $(\frac7{25};\frac{24}{25})$ | $\frac17$ | $(\frac{24}{25};\frac7{25})$ | $7,24,25$ |

Tám sợi dây mà chỉ có bốn khung. Tám cái đinh thì khác nhau cả, đúng như phải thế. Nhưng cái khung nào cũng có thể nằm trên cạnh góc vuông ngắn hoặc trên cạnh góc vuông dài, nên có hai cái đinh cho mỗi khung. Nhìn một độ dốc, làm sao biết nó ghép đôi với độ dốc nào? Hãy đặt $m+n$ và $m-n$ vào chỗ của $m$ và $n$, rồi nhân ra:

$$\begin{gathered}(m+n)^2-(m-n)^2=2\cdot 2mn\\ 2(m+n)(m-n)=2\cdot(m^2-n^2)\end{gathered}$$

Đó chính là hai cạnh góc vuông cũ, dài gấp đôi, và đã đổi chỗ cho nhau. Vậy $\frac nm$ ghép đôi với $\frac{m-n}{m+n}$. Với $\frac12$ ta được $\frac{2-1}{2+1}=\frac13$. Hồi ta làm khung mà chưa có dây, có lời dặn phải lấy một số chẵn và một số lẻ. Bây giờ bạn thấy nếu không nghe thì ra sao: hai số lẻ cho lại một cái khung đã có, to gấp đôi.

Có độ dốc nào ghép đôi với chính nó không? Nếu có thì hai cạnh góc vuông phải bằng nhau, và hai cái khung như thế ghép lại sẽ thành một cánh cửa vuông có thanh chéo dài đúng số mét nguyên. Không có cánh cửa như thế, và thí nghiệm sau cho ngón tay bạn cảm thấy điều đó.

### 2. Góc giấy tìm ra chỗ sai

Bạn cần một tờ giấy vuông cạnh $12$ xentimét và một cây thước. Gập tờ giấy một lần, từ góc này sang góc đối diện. Ta được một tam giác vuông có hai cạnh góc vuông dài $12$ xentimét. Hãy đo cạnh huyền. Thước chỉ $17$, trông rất vừa. Có đúng thế không? Đừng đo lại. Hãy vừa gập vừa tính.

Gập một cạnh góc vuông cho nằm lên cạnh huyền. Ở góc còn hở ra một tam giác nhỏ, cùng hình dạng với tam giác lớn. Từ hôm ở cầu thang hầm, ta đã biết quy tắc tính các cạnh của nó. Nếu tam giác lớn có hai cạnh góc vuông $q$ và cạnh huyền $p$ thì tam giác nhỏ có hai cạnh góc vuông $p-q$ và cạnh huyền $2q-p$. Làm tiếp như thế với tam giác nhỏ, chừng nào ngón tay bạn còn gập được. Sau mỗi lần gập, hãy ghi lại các số do quy tắc cho ra, bắt đầu từ $12$ và $17$.

![Hình 1. Bốn góc giấy thật, vẽ đúng tỉ lệ với nhau. Dưới mỗi góc là hai cạnh góc vuông và cạnh huyền tính theo quy tắc. Góc cuối được vẽ thêm một lần nữa, to hơn, với các số của quy tắc.](figs/02-vi.svg)

| Góc giấy | Cạnh góc vuông theo quy tắc | Cạnh huyền theo quy tắc | Cạnh góc vuông của giấy | Cạnh huyền của giấy |
|---|---:|---:|---:|---:|
| tờ giấy | 12 | 17 | 12 | 16,97 |
| gập lần 1 | 5 | 7 | 4,97 | 7,03 |
| gập lần 2 | 2 | 3 | 2,06 | 2,91 |
| gập lần 3 | 1 | 1 | 0,85 | 1,21 |

Tờ giấy chẳng làm gì sai. Góc nào cũng là một nửa hình vuông, cho đến góc cuối cùng. Chính các con số mới sai. Lúc đầu số $17$ chỉ dài quá chừng một phần ba milimét, chẳng mắt nào thấy. Sau ba lần gập, quy tắc quả quyết rằng có một tam giác vuông mà hai cạnh góc vuông dài $1$ và cạnh huyền cũng dài $1$. Vô lý, đứng tận cuối phòng cũng thấy. Quy tắc cũng không sai. Nó chỉ truyền lại cái sai vốn nằm trong số $17$. Cái sai ấy to dần lên, trong khi góc giấy thì nhỏ đi.

Đây vẫn là cái cầu thang xuống hầm, lần này được dùng làm kính lúp. Lấy cặp số nguyên khác thì kết cục cũng chẳng khá hơn, vì số nguyên dương không thể nhỏ đi mãi, còn góc của một hình vuông thật thì có thể.

### 3. Viền nhiều bằng ruột

Giờ đến dòng cuối trong tờ giấy của bác Hollakarr. Sàn nhà lát gạch vuông. Những viên sát tường màu sẫm, những viên ở giữa màu sáng. Bác muốn số viên sẫm bằng số viên sáng. Lấy giấy kẻ ô, vẽ một hình chữ nhật, tô các ô ngoài rìa rồi đếm. Sàn $5$ nhân $7$ có $20$ viên sẫm và $15$ viên sáng. Sàn $7$ nhân $7$ có $24$ và $25$, suýt nữa thì được! Theo bạn, có bao nhiêu cái sàn mà số viên sẫm bằng số viên sáng?

![Hình 2. Ba cái sàn. Cái thứ nhất nhiều gạch sẫm quá, cái thứ hai lệch một viên, cái thứ ba là một trong những cái vừa.](figs/03-vi.svg)

Giả sử sàn có $a$ nhân $b$ viên. Viền có $2a+2b-4$ viên, vì viên ở mỗi góc chỉ được đếm một lần. Viền phải bằng nửa tổng số gạch, nên $ab=2(2a+2b-4)$. Chuyển hết sang một vế, ta được $ab-4a-4b+8=0$. Trông chẳng có gì đặc biệt. Nhưng vế trái gần như là một tích, chỉ thiếu có $8$. Vậy ta cộng thêm $8$ vào hai vế:

$$(a-4)(b-4)=8$$

Bây giờ câu hỏi chỉ còn là về các ước của $8$. Các cặp là $1\cdot8$ và $2\cdot4$, cho ta sàn $5$ nhân $12$ và sàn $6$ nhân $8$. Hai thừa số âm thì cho sàn một chiều $3$ và chiều kia $-4$, hoặc $2$ và $0$, chẳng ai muốn đứng trên đó. Vậy trong vô số hình chữ nhật chỉ có hai cái sàn, và sẽ không bao giờ có ai tìm ra cái thứ ba. Bác Hollakarr chọn sàn $6$ nhân $8$.

## Câu đố

Mấy câu đầu dễ. Câu nào cũng chỉ cần giấy bút.

1. Tiệm vừa có thêm loại đồng tiền thứ ba. Bây giờ có đồng $6$, đồng $10$ và đồng $15$, và tiệm vẫn không thối lại. Giá lớn nhất mà không ai trả đúng được là bao nhiêu?
2. Có một câu đố cổ về Diophantus: tuổi thơ của ông chiếm một phần sáu cuộc đời. Thêm một phần mười hai nữa thì ông mọc râu, thêm một phần bảy nữa thì ông lấy vợ. Năm năm sau ông có con trai. Người con sống được bằng nửa đời cha, và cha mất sau con bốn năm. Ông thọ bao nhiêu tuổi? Hãy thử tìm mà không lập phương trình.
3. Tìm mọi cái khung có một cạnh góc vuông bằng $12$, kể cả những khung không nguyên thủy.
4. Từ $(-1;0)$, kéo sợi dây có độ dốc $\frac25$. Bạn được khung nào, và độ dốc ấy ghép đôi với độ dốc nào?
5. Có thể cộng ba lập phương để được $40$ không? Lập phương của số âm cũng được dùng. Hãy nhìn số dư khi chia cho $9$.
6. Những lũy thừa nào của $2$ kém một bình phương đúng $1$?
7. Chứng minh rằng $x^3+2y^3=4z^3$ không có nghiệm nguyên nào ngoài $0,0,0$. Hãy hỏi xem trong ba số, số nào chẵn.
8. Oliver bấm máy tính $3987^{12}+4365^{12}$, rồi bấm $4472^{12}$. Cả hai lần máy đều hiện $6{,}397665635\cdot10^{43}$. "Fermat sai rồi," cậu nói. Hãy chỉ ra, không cần máy tính, rằng hai số ấy không bằng nhau.

::: {.answers}
**Lời giải.**

1. Là $29$. Mọi giá từ $30$ đến $35$ đều trả được: $15+15$, $15+10+6$, $10+10+6+6$, $15+6+6+6$, $10+6+6+6+6$ và $15+10+10$. Mỗi lần thêm một đồng $6$ thì được mọi giá cao hơn. Còn $29$ là số lẻ, nên số đồng $15$ phải là số lẻ, tức là đúng một đồng. Khi đó còn lại $14$ phải trả bằng đồng $6$ và đồng $10$, mà không thối lại thì không trả được.
2. Ông thọ $84$ tuổi. Nếu các phần đều là số năm nguyên thì số tuổi chia hết cho $12$ và cho $7$, tức là bội của $84$, mà $168$ thì chẳng ai sống nổi. Thử lại: $14+7+12+5+42+4=84$. Nếu lập phương trình, các phần của đời ông để lại $\frac{9}{84}$ cho $5+4=9$ năm.
3. Nếu $12$ là cạnh góc vuông thì $c^2-b^2=(c-b)(c+b)=144$. Hai thừa số phải cùng chẵn: $2\cdot72$, $4\cdot36$, $6\cdot24$, $8\cdot18$. Các khung là $12,35,37$, rồi $12,16,20$, rồi $9,12,15$ và $5,12,13$.
4. Với $m=5$ và $n=2$, ta được $21,20,29$. Độ dốc ghép đôi là $\frac{5-2}{5+2}=\frac37$.
5. Không. Lập phương dư $0$, $1$ hoặc $8$, mà dư $8$ cũng như dư $-1$, vì $8=9-1$. Cộng ba số như thế thì được một số từ $-3$ đến $3$. Nhưng $40=36+4$ dư $4$, cũng như dư $-5$.
6. Chỉ có $8=9-1$. Từ $x^2-1=2^k$ suy ra $(x-1)(x+1)=2^k$. Vậy cả hai thừa số đều là lũy thừa của $2$, và chúng hơn kém nhau $2$. Chỉ có $2$ và $4$ là như thế. (Lũy thừa $2^0=1$ không dùng được, vì $2$ không phải là bình phương.)
7. $x^3=4z^3-2y^3$ là số chẵn, nên $x=2u$. Thay vào rồi chia cho $2$: $4u^3+y^3=2z^3$. Vậy $y$ chẵn, $y=2v$, và chia lần nữa ta được $2u^3+4v^3=z^3$. Vậy $z$ cũng chẵn, $z=2w$. Chia cho $2$ thêm một lần, ta lại thấy $u^3+2v^3=4w^3$. Ba số chia đôi cũng là một nghiệm. Thế thì chia đôi nữa cũng là nghiệm, và cứ thế mãi. Chỉ số $0$ mới chịu được chuyện đó.
8. Các chữ số của $3987$ cộng lại bằng $27$, của $4365$ bằng $18$, nên cả hai số chia hết cho $9$, và tổng các lũy thừa của chúng cũng vậy. Các chữ số của $4472$ cộng lại bằng $17$, nên số này không chia hết cho $3$, và lũy thừa của nó cũng thế. Máy tính chỉ hiện mười chữ số, còn hai số kia có tới $44$.
:::

## Sổ tay của cả chương

| Câu hỏi | Câu trả lời của chương | Khi nào phải cẩn thận |
|---|---|---|
| Có trả được giá $c$ bằng đồng $a$ và đồng $b$ không? | Khi và chỉ khi ước chung lớn nhất của $a$ và $b$ là ước của $c$ | Chỉ đúng khi được thối lại |
| Làm sao chứng minh "không bao giờ"? | Số dư, độ lớn, thừa số, hoặc một cầu thang đi xuống | Tìm lâu mà không thấy thì chưa chứng minh được gì |
| Có những cái khung nào? | $m^2-n^2$, $2mn$, $m^2+n^2$ và các bội | Hai số lẻ cho lại khung cũ, to gấp đôi |
| Có tam giác vuông cạnh nguyên nào mà diện tích là bình phương không? | Không. Điều này ta lấy từ cuốn sách tra cứu | Cạnh là phân số cũng không được |
| Từ một điểm làm sao đến mọi điểm? | Kéo dây với từng độ dốc hữu tỉ | Phương trình phải có bậc $2$, và phải có điểm đầu tiên |
| Khi nào có điểm đầu tiên? | Hỏi các dấu và các ước nguyên tố | Với lập phương, qua hết phép thử vẫn có thể không có |
| Khi nào một bình phương thêm hai thành lập phương? | $25+2=27$, và không còn lần nào nữa | Các số mới phải phân tích được theo một cách duy nhất |
| Hai lũy thừa bậc $n$ cộng lại có thành lũy thừa bậc $n$ không? | Không, từ $n=3$ trở đi | Chứng minh trọn vẹn dài hơn cả chương này nhiều |

::: {.verse}
**Trước bữa tối**

| Kéo dây được một cái khung,
| Kéo thêm sợi nữa lại trùng khung xưa.
| Giấy vuông gập mãi chưa vừa,
| Ba bề bằng một, ai ưa góc này!
| Gạch viền sáu, tám xếp ngay,
| Ruột, viền khớp cả, hai tay phủi quần.
| Mèo nằm giấy nháp mấy lần,
| Ba bài giải đẹp lót thân cho mềm.
| Phấn gom đủ, tối dần thêm,
| Chừa trên sàn gạch, cạnh thềm, một câu.
| Người sau mở cửa, cúi đầu,
| Tính xong câu ấy, hồi lâu mới về.
:::

## Cánh cửa tiếp theo

Trước khi khóa cửa, Oliver đọc lại một lượt mọi câu trả lời, và cậu để ý xem lần nào ai là kẻ cản đường. Số $2$ không cho mua cái bản lề. Số $3$ không cho cái đinh nào vào ô cửa thứ hai. Đến số $23$ thì kế hoạch của Lamé hỏng, và trong mọi số mũ lớn hơn $4$, chỉ có các số nguyên tố là cần chứng minh riêng. "Lúc nào cũng là mấy ông ấy," cậu nói.

Thế là cậu lấy phấn viết họ lên mặt bàn thợ, lần lượt từng số: $2,3,5,7,11,13$. Lúc đầu họ đứng sát nhau. Sau số $113$ thì cậu phải đợi rất lâu. Mười ba số đi qua, số nào cũng chia hết cho một số nhỏ hơn, khác $1$, rồi mới đến $127$.

![Hình 3. Các số đến 130. Số nguyên tố nằm trong ô sẫm. Giữa 113 và 127 có mười ba số đi qua mà không có số nguyên tố nào.](figs/04-vi.svg)

Bác Hollakarr ghé đầu vào cửa, thấy mặt bàn kín đặc những số, liền bảo mai bác sẽ bào đi. Giáo sư Abel xin bác khoan cho một ngày. Ông đặt ngón tay lên quãng trống sau số $113$. Đứng sau nhiều câu trả lời trong số này là các số nguyên tố. Từ số này đến số kế tiếp thì bao xa?
