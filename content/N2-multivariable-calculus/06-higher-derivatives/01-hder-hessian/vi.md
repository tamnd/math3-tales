---
title: Độ dốc của độ dốc
form: 2
quote: "Cả đời tôi chưa nói dối câu nào. Tôi chỉ bị người ta dời đi chỗ khác thôi."
by: "Lời tự bào chữa của một cái cột biển"
---

Chẳng ai hỏi cái cột biển xem nó có thích đi dạo không. Mười một mùa đông nay, cột đứng yên trong tuyết, phía trên căn nhà gỗ cuối cùng, và chưa bao giờ phải nhìn một chỗ từ hai phía. Nhưng Oliver là người hay giúp đỡ. Thế là bây giờ cột nằm vắt ngang vai cậu, tấm biển chỉ thẳng lên mây.

Cột ấy là của bác canh tuyết, một bà cụ cao lớn lúc nào cũng khoác cuộn dây thừng trên tay. Việc của bác là báo trước cho những người kéo xe trượt biết con dốc sắp bắt họ làm gì. Vì thế bác đã sơn lên tấm biển hai dòng: ĐÔNG 6, BẮC 5. Dọc sườn núi, bác đo đường bằng dây, mỗi dây dài 100 mét. Vậy tấm biển nói rằng ở đây, ngay chân cột, đi thẳng về đông thì cứ mỗi dây mặt đất cao thêm 6 mét, còn đi thẳng về bắc thì cứ mỗi dây cao thêm 5 mét.

"Bác còn đủ gỗ làm bốn mươi cột nữa," bác bảo Alice. "Chỉ chưa biết phải cắm cách nhau bao xa."

Cô bé chưa kịp nghĩ thì Oliver đã có câu trả lời. Cần gì đến bốn mươi? Một cột tốt là đủ, miễn có người chịu khó vác đi. Nói rồi cậu nhổ cột lên khỏi tuyết và đi về phía đông.

## Tấm biển đúng ở chỗ sai

"Mỗi dây cao thêm 6 mét" không có nghĩa là ai đó đã đi hết một dây để đo. Câu ấy nói về con dốc ngay tại chân cột: bước thêm một mét thì cao hơn chừng 6 xentimét. Ở đâu dốc hơn thì con số ở đó lớn hơn.

![Hình 1. Điều tấm biển nói về chỗ cắm cột. Chiều cao được vẽ phóng lên 8 lần so với chiều dài, nếu không mắt khó mà thấy dốc.](figs/01-vi.svg)

Đi được một dây, Oliver lại cắm cột xuống tuyết. Giáo sư Abel kéo một xe trượt đầy sách đi tới, đọc ĐÔNG 6 rồi bắt đầu kéo. Được mười bước, ông ngồi bệt xuống đống sách và đọc lại tấm biển lần nữa. Ở chỗ này, mỗi dây mặt đất cao thêm tới 24 mét.

Bác canh tuyết thuộc sườn núi của mình và có hẳn một công thức cho nó. Từ nhà bác đi về đông $x$ dây, về bắc $y$ dây, mặt đất cao hơn nhà $f(x,y)=x^3y+y^2$ mét. Cột vốn đứng ở chỗ $(1;\ 2)$. Ở Chương 4, độ dốc theo một trong hai hướng ấy gọi là **đạo hàm riêng**: ta chỉ đi theo hướng đó, tọa độ kia giữ nguyên. Với $x^3y+y^2$, hai đạo hàm riêng là

$$f_x=3x^2y,\qquad f_y=x^3+2y.$$

Chữ nhỏ cho biết ta nhìn về hướng nào: $f_x$ là độ dốc về đông, $f_y$ là độ dốc về bắc. Tại $(1;\ 2)$, ta được $3\cdot1\cdot2=6$ và $1+4=5$, đúng như trên biển. Alice lần lượt thay những chỗ khác vào hai công thức ấy và thầm sơn cho mỗi chỗ một tấm biển riêng.

![Hình 2. Bản đồ với ba tấm biển đúng. Hướng bắc ở phía trên, mỗi tấm biển thuộc về chỗ có dấu chấm của mình.](figs/02-vi.svg)

Tấm biển không hề nói dối. Nó vẫn nói thật, nhưng là nói về nơi nó không còn đứng nữa.

## Mặt đất giữa hai cái cột

Vậy độ dốc là một con số gắn với một chỗ. Sang chỗ bên cạnh đã là một số khác, giống hệt như độ cao cũng đổi từ chỗ này sang chỗ kia. Tấm biển cho biết độ cao thay đổi nhanh hay chậm. Alice bèn hỏi đúng câu ấy về chính độ dốc: ở đây, nếu đi về đông, độ dốc thay đổi nhanh đến đâu?

Công thức $3x^2y$ trả lời được. Từ cột, cô đi về đông một phần mười dây, rồi một phần trăm, rồi một phần nghìn, và ghi lại con số trên tấm biển đúng lớn thêm bao nhiêu. Sau đó cô chia cho độ dài của bước đi, vì cô muốn biết mức tăng tính cho cả một dây, như tấm biển vẫn tính theo dây.

| Bước về đông | Độ dốc về đông ở cuối bước | Tăng thêm | Mức tăng cho mỗi dây |
|---:|---:|---:|---:|
| 0,1 | 7,26 | 1,26 | 12,6 |
| 0,01 | 6,1206 | 0,1206 | 12,06 |
| 0,001 | 6,012006 | 0,012006 | 12,006 |

Bước càng nhỏ, con số ở cột cuối của bảng càng tiến về 12. Con số ấy là độ dốc của độ dốc. Ở trường người ta gọi là **đạo hàm riêng cấp hai**, vì đã lấy đạo hàm hai lần, và viết là $f_{xx}$. Bác canh tuyết thì gọi là **độ cong của dốc**. Ở đây, tại chân cột và theo hướng đông, độ cong là 12.

Không có công thức cũng tìm được độ cong ấy, chỉ cần một cây thước thăng bằng. Bác canh tuyết đo mười mét ngay trước cột và mười mét ngay sau cột. Đoạn đầu mặt đất cao thêm $0{,}542$ mét, đoạn sau cao thêm $0{,}662$ mét. Nếu mặt đất thẳng thì hai số này phải bằng nhau. Ở đây đoạn sau tăng nhiều hơn $0{,}12$ mét, và chia cho bình phương của bước đi, ta lại gặp độ cong:

$$\frac{0{,}662-0{,}542}{0{,}1^2}=\frac{0{,}12}{0{,}01}=12.$$

Sao lại bình phương? Độ cao tăng thêm chia cho bước đi thì ra độ dốc. Hiệu của hai độ dốc, chia cho bước đi giữa chúng, thì ra độ cong. Thế là ta đã chia cho bước đi hai lần.

![Hình 3. Hai đoạn mười mét, một đoạn trước cột, một đoạn sau cột. Đường đứt nét là đoạn đầu kéo dài ra, không đổi dốc. Mặt đất cao hơn đường ấy 12 xentimét.](figs/03-vi.svg)

## Dốc là một chuyện, cong là chuyện khác

Dấu của độ cong cho biết mặt đất rời khỏi đường thẳng về phía nào. Dấu cộng thì mặt đất cong lên, như lòng bát. Dấu trừ thì cong xuống, như chóp mũ. Nơi nào mặt đất chạy theo một đường thẳng thì độ cong bằng 0, dù đường ấy có dựng đứng như cái thang.

![Hình 4. Ba mặt đất có cùng độ dốc ở chính giữa. Đường đứt nét là độ dốc ấy. Chỉ có độ cong khác nhau.](figs/04-vi.svg)

Ngược lại, một chỗ bằng phẳng vẫn có thể cong rất mạnh. Trên một đỉnh núi tròn, độ dốc theo hướng nào cũng bằng 0, vậy mà bước sang bên nào cũng là đi xuống. Trong nhà gỗ có treo tấm bản đồ lớn, đo đường bằng kilômét. Ở đỉnh núi trên bản đồ ấy, độ dốc bằng 0 còn độ cong là $-600$.

## Bốn độ cong

"Nhưng dòng kia vẫn dùng được," Oliver nói. Cậu đã quay lại, tay còn xoa vai. "Tớ đi về đông cơ mà. Chỉ có dòng ĐÔNG sai thôi, chứ dòng BẮC thì liên quan gì."

Nghe rất có lý, thế mà không đúng. Cách cột một dây về phía đông, độ dốc về bắc là 12 chứ không còn là 5. Đi về đông thì độ dốc về bắc cũng đổi, và đi về bắc thì độ dốc về đông cũng đổi. Trên biển có hai con số, dưới chân có hai hướng đi, thành ra có bốn câu hỏi. Alice hỏi từng câu bằng những bước nhỏ. Chẳng hạn, với độ dốc về bắc trên đường đi về đông, bước $0{,}1$ cho $5{,}331$, tức là tăng $3{,}31$ cho mỗi dây, bước $0{,}01$ cho $3{,}0301$, và các số ấy tiến về 3. Đây là cả bốn câu trả lời ở chân cột:

| | Đi về đông | Đi về bắc |
|---|---:|---:|
| Mỗi dây, dòng ĐÔNG tăng thêm | 12 | 3 |
| Mỗi dây, dòng BẮC tăng thêm | 3 | 2 |

Mỗi hàng ứng với một dòng trên biển, mỗi cột của bảng ứng với một hướng đi. Hai số trên đường chéo từ góc trên bên trái xuống góc dưới bên phải là những độ cong ta đã biết. Hai số còn lại gọi là **đạo hàm riêng hỗn hợp**, vì có cả hai hướng cùng góp mặt. Chúng đo cái gì trên mặt đất?

Alice tìm ra câu trả lời trên một sườn dốc có công thức $xy$. Đi về đông thì mặt đất thẳng ở mọi chỗ, đi về bắc cũng vậy, nên cả hai độ cong đều bằng 0. Có thể dựng sườn dốc này bằng những thanh gỗ thẳng. Ấy vậy mà nó không phẳng. Độ dốc về đông là $y$: ở mép dưới là 0, lên phía bắc một dây là 1, rồi 2. Thanh sau dốc hơn thanh trước một chút, như cánh chong chóng vặn dần từ trong ra ngoài. Đạo hàm hỗn hợp đo **độ vặn** ấy.

![Hình 5. Mặt đất có độ cao xy. Bên trái là những thanh gỗ thẳng, bên phải là bản đồ ghi độ dốc của từng thanh. Cứ đi về bắc một dây, độ dốc tăng thêm 1.](figs/05-vi.svg)

Viết bốn số như thế thì phải có thứ tự. Ký hiệu $f_{xy}$ nghĩa là $(f_x)_y$: trước hết lấy độ dốc theo $x$, sau đó xem nó đổi ra sao theo $y$. Các chữ được đọc từ trái sang phải, việc nào làm trước đứng trước. Còn một cách viết nữa, dùng dấu $\partial$ cong cho mỗi lần lấy đạo hàm. Theo cách ấy, vẫn số đó được viết là

$$f_{xy}=\frac{\partial^2f}{\partial y\,\partial x}.$$

Lần này thứ tự lại ngược. Cứ nghĩ đến tất và giày: cái gì sát bàn chân nhất là cái đã xỏ vào trước, mà ở đây $x$ đứng sát $f$ nhất. Tại chân cột, $f_{xy}$ là số 3 ở hàng trên, còn $f_{yx}$ là số 3 ở hàng dưới.

## Bác canh tuyết sơn thêm gì

Một bảng số có hàng và cột gọi là một **ma trận**. Ma trận gồm bốn đạo hàm riêng cấp hai là **ma trận Hesse** của $f$, ký hiệu là $H_f$:

$$H_f=\begin{pmatrix}f_{xx}&f_{xy}\\f_{yx}&f_{yy}\end{pmatrix},\qquad H_f(1;\ 2)=\begin{pmatrix}12&3\\3&2\end{pmatrix}.$$

Hai dòng trên biển, $(f_x;\ f_y)$, gộp lại chính là mũi tên mà Chương 4 gọi là **gradient**. Tấm biển cho biết độ cao thay đổi thế nào, còn ma trận Hesse cho biết chính tấm biển thay đổi thế nào, theo từng hướng đi. Nhờ vậy bốn con số này có ích cho người kéo xe. Từ cột, đi về đông 10 mét và về bắc 20 mét, tức là $0{,}1$ dây và $0{,}2$ dây, rồi sửa mỗi dòng bằng hàng của nó:

$$6+12\cdot0{,}1+3\cdot0{,}2=7{,}8,\qquad5+3\cdot0{,}1+2\cdot0{,}2=5{,}7.$$

Ở chỗ ấy, hai công thức $3x^2y$ và $x^3+2y$ cho $7{,}986$ và $5{,}731$. Tấm biển đã sửa chưa đúng hẳn, vì dọc đường chính các độ cong cũng thay đổi. Nhưng tấm biển cũ vẫn ghi 6 và sai gần 2, còn tấm biển đã sửa sai chưa tới $0{,}2$.

Giờ thì Alice trả lời được bác canh tuyết. Giả sử không dòng nào được phép sai quá 1. Đi về đông, dòng ĐÔNG tăng 12 cho mỗi dây, nên chỉ cần một phần mười hai dây, khoảng 8 mét, là đã tăng 1. Đi về bắc thì phải một phần ba dây, khoảng 33 mét. Không có khoảng cách nào hợp với cả ngọn núi. Mỗi chỗ có bốn số riêng, và ở đâu các số ấy lớn thì cột phải cắm dày.

![Hình 6. Quanh cột, vùng màu xám gồm những chỗ mà cả hai dòng của tấm biển cũ sai không quá 1, tính bằng bốn độ cong. Theo chiều đông tây, vùng này rất hẹp.](figs/06-vi.svg)

Bác canh tuyết nhìn vùng xám, nhìn đống gỗ, rồi lấy ra một cây cọ nhỏ. Dưới hai số lớn, bác sơn thêm bốn số bé: 12 và 3, 3 và 2. Có chúng, người đi đường tự sửa được tấm biển, và một cái cột nói thay được cho cả một khoảng tuyết rộng.

Trong không trung, ta còn có thể đi lên. Khi ấy một đại lượng như nhiệt độ có ba độ dốc, mỗi độ dốc lại thay đổi theo ba hướng, nên ma trận có chín số. Chẳng hạn $f(x,y,z)=xyz+x^2$ có ba độ dốc là $yz+2x$, $xz$ và $xy$. Hàng đầu của ma trận cho biết $yz+2x$ thay đổi ra sao theo $x$, $y$ và $z$: đó là $2$, $z$, $y$.

## Con đường đã đi

![Hình 7. Từ độ cao đến bốn độ cong. Mỗi bước đều hỏi cái đứng trước thay đổi nhanh đến đâu.](figs/07-vi.svg)

Oliver vác cột về chỗ cũ rồi giẫm tuyết quanh chân cột cho chắc. Cậu thấy mình mắc nợ nó. Trong túi chẳng có gì, cậu đành tặng cột một bài thơ:

::: {.verse}
**Cái cột thật thà**

| Cột kia đứng giữa tuyết dày,
| Nói câu nào cũng đúng ngay chỗ mình.
| Có người tốt bụng thình lình
| Vác đi cho biết dáng hình núi non.
| Đường xa, lời vẫn vẹn tròn,
| Mà sườn núi ấy chẳng còn như xưa.
| Bạn ơi, chớ mắng nói bừa,
| Hỏi nơi cột đứng khi chưa bị dời.
:::

Alice vẫn nhìn mấy con số bé trên biển. Mang dòng ĐÔNG đi về bắc, mỗi dây nó tăng 3. Mang dòng BẮC đi về đông, nó cũng tăng đúng 3. Đó là hai câu hỏi khác nhau, đo trên hai con đường khác nhau, và hai công thức $3x^2y$ với $x^3+2y$ trông chẳng giống nhau chút nào. Hai câu trả lời trùng nhau là do may mắn chăng?

## Bí mật toán học

> Cho hàm số $f$ của hai biến $x$ và $y$, có các đạo hàm riêng $f_x$ và $f_y$. Nếu chính hai hàm này lại có đạo hàm riêng thì các đạo hàm riêng ấy gọi là **đạo hàm riêng cấp hai** của $f$:
>
> $$f_{xx}=(f_x)_x,\quad f_{xy}=(f_x)_y,\quad f_{yx}=(f_y)_x,\quad f_{yy}=(f_y)_y.$$
>
> $f_{xy}$ và $f_{yx}$ là các **đạo hàm riêng hỗn hợp**.
>
> **Ma trận Hesse** của $f$ tại điểm $(a;\ b)$ là
>
> $$H_f(a;\ b)=\begin{pmatrix}f_{xx}(a;\ b)&f_{xy}(a;\ b)\\f_{yx}(a;\ b)&f_{yy}(a;\ b)\end{pmatrix}.$$
>
> Mỗi hàng là gradient của một đạo hàm riêng. Vì thế $H_f$ là ma trận đạo hàm của gradient. Với $n$ biến, ma trận có $n$ hàng và $n$ cột, và ở hàng $i$, cột $j$ là $\dfrac{\partial^2f}{\partial x_j\,\partial x_i}$.

Cách đọc các ký hiệu: $f_x$ là độ dốc theo hướng $x$. Trong $f_{xy}$, chữ thứ nhất cho biết đó là độ dốc nào, chữ thứ hai cho biết ta xem nó thay đổi theo hướng nào. Trong $\dfrac{\partial^2f}{\partial x_j\,\partial x_i}$, các biến được gọi là $x_1,x_2,\ldots,x_n$, số 2 nhỏ ở trên đếm hai lần lấy đạo hàm chứ không phải bình phương, và đạo hàm đứng sát $f$ nhất được lấy trước. Ở Chương 4, ma trận đạo hàm của một ánh xạ có tên là ma trận Jacobi. Vậy ma trận Hesse của $f$ chính là ma trận Jacobi của gradient của $f$.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Độ dốc tại một chỗ | Tấm biển chỉ đúng ở chân cột của mình | Biết ở đây dốc bao nhiêu |
| Đạo hàm riêng cấp hai | Hai đoạn mười mét và hiệu của hai mức tăng | Biết độ dốc đổi nhanh hay chậm |
| Dấu của độ cong | Lòng bát hay chóp mũ | Biết mặt đất rời đường thẳng về phía nào |
| Đạo hàm riêng hỗn hợp | Những thanh gỗ thẳng, thanh sau dốc hơn thanh trước | Thấy được độ vặn mà hai độ cong kia bỏ sót |
| Thứ tự các chữ | Tất và giày | Biết đạo hàm nào được lấy trước |
| Ma trận Hesse | Bốn số bé dưới hai số lớn | Sửa tấm biển sau một bước ngắn |

## Thử nghĩ xem

1. Vẫn sườn dốc $x^3y+y^2$, nhưng ở chỗ $(2;\ 1)$. Tấm biển đúng ở đó ghi gì, và bốn số bé là những số nào?
2. Ba chỗ nằm thẳng hàng, chỗ nọ cách chỗ kia một dây, có độ cao 10, 14 và 15 mét. Mặt đất ở đó giống lòng bát hay giống chóp mũ? Hiệu của hai mức tăng là bao nhiêu?
3. Một sườn dốc khác có công thức $6x^2+3xy+y^2$. Hãy tìm bốn đạo hàm riêng cấp hai. Chúng có gì đặc biệt đối với bác canh tuyết và đống gỗ của bác?

::: {.answers}
**Lời giải.** 1. ĐÔNG $3\cdot4\cdot1=12$ và BẮC $8+2=10$. Công thức của bốn số bé là $6xy$, $3x^2$, $3x^2$ và $2$, nên đó là 12 và 12, 12 và 2. 2. Hai mức tăng là 4 và 1. Mặt đất vẫn lên nhưng lên chậm dần: hiệu là $1-4=-3$, giống chóp mũ. 3. Hai độ dốc là $12x+3y$ và $3x+2y$, nên bốn số là 12 và 3, 3 và 2, và ở mọi chỗ đều như thế. Một bộ số bé là đủ cho cả sườn núi, và tấm biển đã sửa thì đúng hoàn toàn, dù đi xa đến đâu. Công thức nào mà mỗi số hạng có nhiều nhất hai thừa số $x$ hoặc $y$ cũng đều như vậy.
:::

## Ghi chú lịch sử

**Cái tên lẽ ra đã khác.** Ma trận này mang tên Ludwig Otto Hesse, người thành phố Königsberg, từng dạy vật lý và hóa học ở một trường dạy nghề. Vào những năm 1840, ông dùng định thức của các đạo hàm cấp hai này khi nghiên cứu các đường cong. Người đặt tên là James Joseph Sylvester, và đặt xong ông đã phân vân ngay. Ông viết rằng định thức Hesse, "hay như đáng lẽ phải gọi, định thức Boole thứ nhất". Cái tên "đáng lẽ phải gọi" đã bị quên, còn cái tên kia ở lại trong sách, dùng cho bảng ghi mọi độ dốc của độ dốc.

*Nguồn: J. Miller, "Earliest Known Uses of Some of the Words of Mathematics (H)", MacTutor; J. J. O'Connor và E. F. Robertson, "Ludwig Otto Hesse", MacTutor.*

**Độ cong trên núi thật.** Cơ quan cảnh báo tuyết lở của Canada dạy người trượt tuyết nhìn cả hình dạng của sườn dốc chứ không chỉ nhìn độ dốc. Khi đi xuống mà dốc ngày càng đứng, sẽ có một chỗ góc dốc thay đổi nhiều nhất, và tuyết thường nứt gãy ngay ở đó hoặc ngay phía dưới. Những sườn dốc thoải dần về phía thung lũng nói chung an toàn hơn, nhưng đã đủ dốc thì hình dạng nào cũng có thể lở. Hai chỗ dốc như nhau vẫn có thể nguy hiểm khác nhau, vì độ dốc của độ dốc ở đó khác nhau.

*Nguồn: Avalanche Canada, AvySavvy, "Slope Size and Shape".*
